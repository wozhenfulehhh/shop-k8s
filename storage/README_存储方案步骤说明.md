# Kubernetes 本地存储替代方案指南

如果你不使用 `local-path-provisioner` 插件，可以通过以下三种自带的方式解决 PVC 挂载问题。文件已经为你准备在当前 `storage/` 目录下。

## 方案 1：直接使用 HostPath (最简单，无需额外组件)
不使用 PVC 和 PV，直接在 Pod 定义中挂载宿主机的真实目录。
* **前提**：因为你是双节点集群，Pod 可能在两个节点间飘移。因此**必须配合 `nodeName`**（将 Pod 绑死在某台指定的机器上），否则 Pod 飘到另一台机器时会找不到之前存的数据。
* **步骤**：
  1. 在你打算运行 MySQL 的那台节点上，手动创建目录：`sudo mkdir -p /data/k8s/mysql && sudo mkdir -p /data/k8s/backend`
  2. 给目录赋权：`sudo chmod -R 777 /data/k8s`
  3. 参考 `方案1_HostPath直挂.yaml`，修改你的 `k8s/mysql.yaml` 和 `k8s/backend.yaml`（删掉原本顶部的 PVC 声明，并将 volumes 替换为 hostPath）。

---

## 方案 2：创建静态 PV (Static PV，原生标准标准写法)
保留你目前 `k8s/mysql.yaml` 里的 `PersistentVolumeClaim (PVC)` 声明，我们手动写一份 `PersistentVolume (PV)` 去和它对接。
* **前提**：同样使用宿主机的本地目录，也存在 Pod 飘移导致数据找不到的风险（除非配合 nodeAffinity）。
* **步骤**：
  1. 在**某一台指定的节点**上手动创建数据目录：`sudo mkdir -p /mnt/data/mysql && sudo mkdir -p /mnt/data/backend`
  2. 给目录赋权：`sudo chmod -R 777 /mnt/data`
  3. 执行应用我为你准备好的 PV 配置文件：
     ```bash
     kubectl apply -f storage/方案2_静态PV配置.yaml
     ```
  4. PV 创建后，Kubernetes 会自动将它们与你的 PVC 绑定。然后你直接 `kubectl apply -f k8s/` 即可。

---

## 方案 3：使用 NFS 网络文件系统 (生产级推荐，不怕漂移)
用一台节点充当 NFS 存储服务器，所有的 K8s Pod 都通过网络去读写那个服务器上的目录。这样无论 MySQL 跑在 Master 还是 Worker，数据都在同一个地方。
* **步骤**：
  **第 1 步：在其中一台机器（例如 Master）安装并配置 NFS 服务**
  ```bash
  sudo apt-get update
  sudo apt-get install -y nfs-kernel-server
  
  # 创建共享目录
  sudo mkdir -p /data/nfs/mysql
  sudo mkdir -p /data/nfs/backend
  sudo chown nobody:nogroup /data/nfs/mysql /data/nfs/backend
  sudo chmod -R 777 /data/nfs
  
  # 配置共享权限 (假设你的内网网段是 192.168.200.0/24)
  echo "/data/nfs *(rw,sync,no_subtree_check,no_root_squash)" | sudo tee -a /etc/exports
  sudo exportfs -a
  sudo systemctl restart nfs-kernel-server
  ```

  **第 2 步：在所有 Worker 节点安装 NFS 客户端**
  ```bash
  sudo apt-get install -y nfs-common
  ```

  **第 3 步：在 K8s 中创建指向该 NFS 的 PV**
  你需要先打开 `storage/方案3_NFS网络存储.yaml`，将里面的 `server: 192.168.200.10` 替换为你真实安装了 NFS 服务的机器的 IP。
  然后执行：
  ```bash
  kubectl apply -f storage/方案3_NFS网络存储.yaml
  ```
  
  **第 4 步**：直接执行你的 `kubectl apply -f k8s/`，此时你的 PVC 会自动与 NFS PV 绑定！