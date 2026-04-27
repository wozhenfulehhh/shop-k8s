# Kubernetes 双节点集群部署与本地 Docker 镜像使用指南

本指南涵盖在两台已安装 Docker (v29.4.1) 的 Ubuntu 虚拟机上搭建 Kubernetes 双节点集群，并使用本地构建的 Docker 镜像部署应用。

由于 Kubernetes 1.24+ 移除了 Dockershim，默认容器运行时为 `containerd`（安装 Docker 时已自带）。

## 第一阶段：准备工作（所有节点执行）

### 1. 关闭 Swap 交换分区
Kubernetes 要求关闭 Swap，否则 `kubelet` 将无法启动。
```bash
sudo swapoff -a
# 永久关闭：编辑 /etc/fstab 文件，注释掉包含 swap 的那一行
sudo sed -i '/ swap / s/^\(.*\)$/#\1/g' /etc/fstab
```

### 2. 配置网络转发和 iptables
```bash
cat <<EOF | sudo tee /etc/modules-load.d/k8s.conf
overlay
br_netfilter
EOF

sudo modprobe overlay
sudo modprobe br_netfilter

cat <<EOF | sudo tee /etc/sysctl.d/k8s.conf
net.bridge.bridge-nf-call-iptables  = 1
net.bridge.bridge-nf-call-ip6tables = 1
net.ipv4.ip_forward                 = 1
EOF

sudo sysctl --system
```

### 3. 配置 Containerd 作为运行时引擎
使 Containerd 配合 Kubernetes 的 Cgroup 驱动，并修复国内网络导致的拉镜像超时异常：
```bash
sudo mkdir -p /etc/containerd
containerd config default | sudo tee /etc/containerd/config.toml

# ⚠️ 坑点1：修改 Cgroup 驱动为 systemd，否则 Kubelet 会因为驱动不匹配频繁崩溃重启
sudo sed -i 's/SystemdCgroup = false/SystemdCgroup = true/' /etc/containerd/config.toml

# ⚠️ 坑点2：将内置的 pause 镜像替换为阿里云源，否则 Master 初始化时所有的 K8s 核心容器都会一直拉取失败！
# (注意：3.10.1 是当前生成的默认版本，如果后期有变，请用 grep sandbox_image /etc/containerd/config.toml 自行确认版本号并替换)
sudo sed -i 's|registry.k8s.io/pause:3.10.1|registry.aliyuncs.com/google_containers/pause:3.10.1|g' /etc/containerd/config.toml

# 重启使其生效
sudo systemctl daemon-reload
sudo systemctl restart containerd
```

---

## 第二阶段：安装 K8s 组件（所有节点执行）

安装 `kubeadm`、`kubelet` 和 `kubectl`。
```bash
sudo apt-get update
sudo apt-get install -y apt-transport-https ca-certificates curl gpg

# 下载公钥（以阿里云镜像源为例以加快速度）
curl -fsSL https://mirrors.aliyun.com/kubernetes-new/core/stable/v1.30/deb/Release.key | sudo gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg

# 添加 Kubernetes apt 仓库
echo 'deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://mirrors.aliyun.com/kubernetes-new/core/stable/v1.30/deb/ /' | sudo tee /etc/apt/sources.list.d/kubernetes.list

# ⚠️ 坑点3：清除 Ubuntu ISO 装机自带的 cdrom 挂载源，否则直接 update 会因找不到介质而报没有 Release 文件错误
sudo sed -i '/cdrom/d' /etc/apt/sources.list

sudo apt-get update
sudo apt-get install -y kubelet kubeadm kubectl
sudo apt-mark hold kubelet kubeadm kubectl
```

---

## 第三阶段：初始化 Master 节点（仅 Master 节点执行）

### 1. 初始化集群
设置 Pod 网络的网段（例如 Flannel 默认用 `10.244.0.0/16`）：
```bash
sudo kubeadm init --apiserver-advertise-address=192.168.200.10 --pod-network-cidr=10.244.0.0/16 --image-repository registry.aliyuncs.com/google_containers
```
*💡 执行成功后，屏幕最后会输出一串 `kubeadm join ...` 命令，请**保存该命令**用于接入 Worker 节点！*

### 2. 配置 kubectl 访问权限
```bash
mkdir -p $HOME/.kube
sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config
```

### 3. 安装 Pod 网络插件 (Flannel)
```bash
kubectl apply -f https://github.com/flannel-io/flannel/releases/latest/download/kube-flannel.yml
```

---

## 第四阶段：加入 Worker 节点（仅 Worker 节点执行）

> **⚠️ 重要排错警告：** 在 Worker 节点执行 join 命令之前，**绝不能跳过第一阶段的环境准备**！必须保证 Worker 节点一样设置好了 `containerd` 的 `sandbox_image`（指向阿里源）等内容，否则此节点将永远无法拉起应用 Pod，长期陷入 ErrImagePull 等状态！

在 Worker 节点上执行在 Master 节点保存的 `kubeadm join` 命令，例如：
```bash
sudo kubeadm join 192.168.200.10:6443 --token 8vx57q.ay490zsbwst5uprz \
        --discovery-token-ca-cert-hash sha256:109421a2dfb35fbb281fdca3b2974e640fc962479446df63cf4c10298a130264
```

在 Master 节点上运行 `kubectl get nodes`，查看节点状态是否变为 `Ready`。

---

## 第五阶段：使用本地 Docker 镜像

本地构建的 Docker 镜像存在于 Docker Daemon 中，而 K8s (Containerd) 默认在 `k8s.io` 命名空间中寻找镜像。

### 方案 A：手动导入镜像（推荐用于简单测试）

> **⚠️ 注意：需要在哪些节点导入？**
> K8s 会根据调度算法把 Pod 随机分配到任何可用的节点上（通常是 Worker，有时也会调度到去除了污点的 Master），因此，**如果你不知道 Pod 最终会落在哪个节点上，最保险的做法是在所有的节点（Master 和 Worker）都导入一遍这些 tar 包！**

1. 在构建镜像的机器上，将 Docker 镜像保存为 tar 文件：
# -o前面的是镜像名称，可能会有所不同，按实际的来
   ```bash
   docker save my-frontend:latest -o my-frontend.tar
   docker save my-backend:latest -o my-backend.tar
   docker save my-mysql:latest -o my-mysql.tar
   ```

2. 将这些 `tar` 文件通过 SCP 等方式拷贝至**所有的节点**。

3. 在**所有的节点**上，将 tar 包导入到 containerd 的 `k8s.io` 命名空间中：
   ```bash
   sudo ctr -n=k8s.io images import my-frontend.tar
   sudo ctr -n=k8s.io images import my-backend.tar
   sudo ctr -n=k8s.io images import my-mysql.tar
   ```

4. **更新 K8s YAML 配置**：
   在 `k8s/frontend.yaml` 和 `k8s/backend.yaml` 等部署文件中，将镜像提取策略配置为 `IfNotPresent` 或 `Never`：
   ```yaml
   containers:
     - name: frontend
       image: my-frontend:latest
       imagePullPolicy: IfNotPresent  # 关键：优先使用本地镜像
   ```

### 方案 B：搭建本地私有镜像仓库（推荐用于长期使用）
##方案B我没有实现，我用的是本地镜像，所以文件里并没有registry:2镜像，有需要的请自行去搭建registry私有仓库，127.0.0.1记得要改成实际IP地址
1. 启动本地仓库 Registry：
   ```bash
   docker run -d -p 5000:5000 --restart=always --name registry registry:2
   ```

2. 为本地镜像打标签并推送：
##其余两个镜像也是如此操作
   ```bash
   docker tag my-frontend:latest 127.0.0.1:5000/my-frontend:latest
   docker push 127.0.0.1:5000/my-frontend:latest
   ```

3. 更新 yaml 配置文件中的镜像地址为 `<局域网IP>:5000/my-frontend:latest`。

---

## 部署测试
确保镜像已导入并修改 yaml 文件后，执行部署：
```bash
kubectl apply -f k8s/
```
排错指令：
* `kubectl get pods -A` （查看 Pod 状态）
* `kubectl describe pod <pod-name>` (查看是否出现 ErrImagePull 报错并分析原因)
