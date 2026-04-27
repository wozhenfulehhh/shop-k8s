# 智能电商购物平台 (AI-Powered E-Commerce Platform)

## 📖 项目概述
本项目是一个前后端分离构建的现代化智能电商购物平台。系统旨在提供一套完整的在线购物解决方案，包含面向普通用户的前台购物商城以及面向平台管理员的后台管理系统。系统不仅实现了标准的电商业务流程（浏览、收藏、加购、下单、评价等），更突破性地接入了大模型 AI 功能，提供了智能导购与后台智能助手服务。

同时，本项目具备高度灵活的现代云原生架构，全面支持 **Docker 容器化构建压缩** 与 **Kubernetes (K8s) 容器编排部署**，支持在个人主机或多节点云服务器上实现敏捷上线。

---
### 这个版本是改了网络请求和依赖的，适配的是Linux下的运行，要是想要在windows下运行，要修改vue前端文件的网络接口（api），针对windows的是有另一个版本。
* 后端如何打包，在springboot目录下，执行mvn clean install就可以在target目录下看见打包好的jar包。如果要执行的话，直接点击idea的绿色启动按钮或者运行springboot\src\main\java\com\example\springboot\SpringbootApplication.java这个文件就行

* 前端如何打包，在vue目录下，运行npm install编译，再运行npm run serve命令就可以启动项目前端


## 🛠️ 技术框架
*   **前端端 (Frontend)**：Vue.js + Element UI 框架（实现了美观的响应式页面与优雅的交互组件，如带本地检索的分页收藏器）
*   **后端侧 (Backend)**：Spring Boot (Java 17) 开发，提供安全高效的 RESTful API 接口架构
*   **数据库 (Database)**：MySQL 关系型数据库，存储商品、订单、用户信息及评论（附带完整的数据表结构 `bli_mall.sql`）
*   **容器化与部署 (DevOps)**：Docker + Docker Compose + Kubernetes (containerd 容器运行时支持)
*   **AI 接入**：基于大模型构建的自然语言对话与数据处理接口

---

## 🚀 系统功能模块

### 🛒 1. 前台客户端 (面向消费者)
*   **用户模块**：用户注册、登录、个人信息修改、密码重置。
*   **商品浏览与检索**：首页商品展示、商品详情查看、分类浏览设计。
*   **搜藏与购物车**：支持商品一键加入购物车、加入收藏栏，包含实时的本地搜索过滤与美化的分页查询组件。
*   **订单流程**：购物车结算、生成订单、查看历史订单记录。
*   **互动反馈**：商品评论与评价体系。

### ⚙️ 2. 后台管理端 (面向管理员)
*   **商品与分类管理**：动态上架下架商品，管理商品库存、描述、价格和封图；商品分类 (Type) 配置。
*   **订单与用户管控**：全体用户名单管理、订单状态追踪与发货处理 (Orders)。
*   **日常运营维护**：首页轮播图配置 (Carousel)、全站系统公告发布 (Notice)、评论数据审核。

---

## ✨ 核心亮点：AI 智能化功能的接入

为提升商业化能力，商城系统与大语言模型 (LLM) 进行了深度对接（参考 `电商平台AI功能规划指南.md`），使系统具备了“灵魂”：
1.  **前端 AI 智能客服 (`AiChatbot.vue`)**：为前台消费者准备的贴心智能客服机器人。用户可使用自然语言进行商品询问、购物指南甚至常见问题解答，不仅减轻了平台的人工客服压力，还大幅拉高了用户的科技体验感。
2.  **后台 AI 商品文案助手 (`AiAssistant.vue`)**：专为系统管理员打造的智能电商文案生成工具。管理员在后台上架或编辑商品时，可利用大模型一键生成极具吸引力的商品详情介绍、营销爆款文案和推广话术，极大提升了电商店铺的日常运营与上新效率。

---

## 📦 部署与使用向导

本项目抛弃了传统的部署方式，全面拥抱 **云原生微服务架构**，你可以根据你的硬件环境选择最匹配的部署方案。

### 方式一：Docker Compose 快速拉起（适合单机测试/极速体验）
项目内提供了 `docker-compose.yml` 及其对应的多种环境 `Dockerfile`。
1.  在 `shop` 根目录下，将项目一键打包并启动：
    ```bash
    docker-compose up -d --build
    ```
2.  系统会自动构建 Vue 前端镜像、SpringBoot 后端镜像以及内置了 `bli_mall.sql` 的 MySQL 镜像。
3.  自动启动后，通过对应的映射端口（IP）直接访问测试。

### 方式二：Kubernetes (K8s) 双节点集群部署（适合高可用生产环境）
如果你拥有 Kubernetes 集群（如单 Master + 多 Worker），我们为你准备好了标准的 K8s 描述清单。（k8s目录下还有ubuntu系统安装k8s集群和部署服务的具体操作）
1.  **进入环境配置目录**：进入 `k8s/` 目录，这里包含了 `frontend.yaml`、`backend.yaml` 和 `mysql.yaml`。
2.  **构建并导入本地镜像**：使用 Docker 构建出 `shop-vue:v3`、`shop-backend:v3`、`shop-mysql:v3` 等镜像并使用 `ctr` 导入到 K8s 的 containerd 命名空间。（shop v3是当前最终版本）
3.  **配置持久化存储**：
    *   如果你有持久化保存图片(`files/`)和数据库的需要，可一键部署 `storage/方案3_NFS网络存储.yaml` 或直挂宿主机。
    *   (进阶)：后端镜像默认已注入了 `initContainers` 启动迁移搬运逻辑，即使 K8s 分配全新 PVC 硬盘，也会自动同步原有图片资源！
    * storage文件夹下是关于存储的三个解决方案，本项目采取了方案三，如果对另外两个方案感兴趣可以去试试。（不保证k8s项目的yaml文件适配）
    * 以下方法是轻量级的本地路径存储分配器（是更为简单的方式，但是该项目不保证k8s项目的yaml文件适配）
    # 1. 安装本地存储插件
    kubectl apply -f https://raw.githubusercontent.com/rancher/local-path-provisioner/v0.0.28/deploy/local-path-storage.yaml

    # 2. 将其设置为集群的“默认存储类”
    kubectl patch storageclass local-path -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'
4.  **一键应用清单部署**：
    ```bash
    kubectl apply -f k8s/
    ```
5.  网络分配完成后，访问 K8s 所在节点的 NodePort（如 `:30080`），即可看到具备集群负载能力的高可用商城页面。

---

## 📁 核心目录结构说明
```text
/shop
 ├── docker-compose.yml   # Docker Compose 核心编排文件
 ├── Dockerfile.*         # 各服务(后端/前端/数据库)镜像构建清单
 ├── bli_mall.sql         # 商城数据库核心建表与数据脚本
 ├── springboot/          # Java SpringBoot 后台源码
 ├── vue/                 # Vue 前端页面与组件源码
 ├── k8s/                 # Kubernetes 部署清单及说明(含高可用 YAML)
 ├── storage/             # K8s 本地及 NFS 持久化存储解决方案配置文件
 └── modification/        # 补丁文件、AI 企划指南、迭代测试文件暂存区（垃圾文件）
```