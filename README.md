# 家庭后台 — 黑客松 MVP

## 项目简介
这是一个专为家庭心智负担可视化和重新分发设计的 To-Do 协作系统。
旨在显性化家庭中那些常常被忽视的“规划性、心智性劳动”（比如预约复诊、记得买药、准备手工材料），并让责任真正能够被家庭成员“看见并接住”。

---

## 技术架构
* **前端**：Vite + React (适配 H5 移动端展示)
* **后端**：Python + FastAPI (Restful API + Swagger 交互文档)
* **数据库**：MySQL (本地开发与演示)
* **AI 字段提取**：通义千问 (Qwen API)

---

## 快速上手：后端开发环境搭建（Windows / Miniconda3 指南）

本项目后端开发在 Windows 下推荐使用 **Miniconda3** 来管理 Python 虚拟环境。请按照以下步骤操作：

### 第一步：安装 Miniconda3 (如已安装可跳过)
1. 前往官网下载并安装 [Miniconda3 Windows 安装包](https://docs.conda.io/en/latest/miniconda.html)。
2. 安装时建议勾选 "Add Miniconda3 to my PATH environment variable"（或者安装完成后从 Windows 开始菜单中打开 **Anaconda Prompt** 进行终端操作）。

### 第二步：利用 Conda 创建虚拟环境
打开你的命令行终端（在项目目录下打开 **Anaconda Prompt** 或系统的 `cmd` 窗口），运行以下指令：

```bash
# 1. 创建一个名为 family_env 的虚拟环境，并指定 Python 版本为 3.10
conda create -n family_env python=3.10 -y

# 2. 激活刚刚创建的虚拟环境
conda activate family_env
```
> **提示**：每次你关闭命令行窗口重新打开时，都需要在项目目录下运行 `conda activate family_env` 来激活虚拟环境。

### 第三步：安装依赖库
确保终端已激活 `family_env` 环境（终端路径前面会显示 `(family_env)` 标识），运行以下命令安装 Python 库依赖：

```bash
# 使用清华源加速下载
pip install -r backend/requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 第四步：配置环境变量 `.env`
1. 在项目 `backend/` 目录下找到 `.env.example` 文件。
2. 复制一份，重命名为 `.env`。
3. 打开 `.env`，修改以下配置：
   * `DB_PASSWORD`：你本地的 MySQL root 用户密码。
   * `DASHSCOPE_API_KEY`：申请到的通义千问 API 密钥。

---

## 数据库初始化 (MySQL)

1. 确认你本地的 MySQL 服务已启动。
2. 登录 MySQL 控制台，或使用 Navicat / DBeaver 等可视化工具连接你的本地 MySQL。
3. 导入位于 `backend/init.sql` 的 SQL 脚本文件：
   ```sql
   -- 你也可以在客户端里直接执行该文件，或者运行以下 SQL 来导入：
   source /你的绝对路径/backend/init.sql;
   ```
4. 导入完成后，会自动创建相应的数据库并填充 4 个家庭测试角色：
   * **唐宁** (Token: `token_tangning`)
   * **唐母** (Token: `token_tangmu`)
   * **唐弟** (Token: `token_tangdi`)
   * **周勉** (Token: `token_zhoumian`)

---

## 启动后端服务

在激活了 `family_env` 虚拟环境的终端中，切换到项目根目录下，运行以下指令启动 FastAPI 后端：

```bash
# 运行 uvicorn 服务器
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

服务启动成功后，在浏览器中打开以下地址：
* **API 接口测试文档**：[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) (Swagger UI)
  > 你可以直接在这个网页上点击各个 API 的 "Try it out" 按钮，填入参数来发送请求，测试任务的增删改查。

---

## Git 协作规范
为了防止多人在同一分支提交引起混乱，请严格遵守以下分支拉取与提交流程：
1. **禁止直推主干**：不能直接把代码 push 到 `main` 或 `master` 分支。
2. **分支隔离**：开始写新功能时，创建独立的分支，例如：`git checkout -b feat/新增家庭待办`。
3. **提交格式**：Commit 描述使用中文。
