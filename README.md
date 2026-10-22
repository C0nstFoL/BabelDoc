# BabelDOC

### PDF 文档翻译，保留原文结构

BabelDOC 是一个面向论文、课程资料和技术文档的 PDF 翻译工具。它基于 [BabelDOC](https://github.com/funstory-ai/BabelDOC) 构建，通过 OpenAI 兼容接口完成翻译，并提供简洁的 Web 界面管理任务和结果。

当前版本：**release1.0.1**

<img width="2940" height="1846" alt="2026-10-27_13-29-25" src="https://github.com/user-attachments/assets/89b2f84c-53bc-449e-bb74-bd397ee35c22" />

开发与发布流程见[私有开发与公开版本发布](docs/development-workflow.md)。

应用按职责拆分在 `babeldoc_app/` 中，入口脚本仅负责启动；模块职责、依赖边界和回归命令见[代码结构](docs/architecture.md)。

## 主要功能

- **双语与纯译文输出**：同时生成双语对照版（Dual）和纯译文版（Mono）。
- **版式友好的 PDF 翻译**：尽量保留原文页面结构、段落和图文布局。
- **兼容主流模型服务**：支持 DeepSeek 及其他 OpenAI 兼容 API。
- **实时任务状态**：查看翻译阶段、耗时、进度和模型响应状态。
- **历史任务管理**：在线预览、下载或删除过去的原文与译文。
- **跨平台部署**：支持 Docker，也支持 Linux 和 Windows 本地运行。
- **可选登录保护**：可通过任意兼容 OpenID Connect 的身份提供商启用登录认证。

## 快速开始

### 方式一：Docker（推荐）

```bash
# 首次运行前，创建持久化文件（宿主机需预先存在，否则 Docker 会误创建为目录）
touch .babeldoc_config.json .babeldoc_history.json
mkdir -p outputs

docker compose up -d --build
```

打开 <http://localhost:7865>，在“管理预设”中填写 API Key、Base URL 和模型名称，即可开始翻译。

修改配置或程序后，可使用以下命令管理服务：

```bash
docker compose restart babeldoc
```

修改 `Dockerfile`、`requirements.txt` 或 `constraints.txt` 后，请重新构建镜像：

```bash
docker compose build babeldoc
docker compose up -d --force-recreate
```

Python 直接依赖在 `requirements.txt` 中固定版本，传递依赖在 `constraints.txt` 中固定为 Python 3.13 / Linux Docker 环境验证的版本。`bitstring` 固定为 `4.3.1`，避免 `5.0.0` 缺少 `BitStream` 导致翻译失败。安装时请使用 `pip install -r requirements.txt`，不要单独升级依赖；其他 Python 版本或平台新增的专属依赖不在此快照的完整验证范围内。

更新依赖时应有意修改对应版本，在独立环境验证后更新约束快照，并重新构建镜像。构建会执行 `pip check` 以及 BitStream、BabelDOC 翻译模块和 OCR 导入检查；依赖冲突或导入不兼容时构建失败。

### 本地运行

```bash
pip install -r requirements.txt
./start.sh start      # 后台启动
./start.sh status     # 查看状态
./start.sh logs       # 查看日志
./start.sh stop       # 停止
```

或直接前台运行：

```bash
python babeldoc_translator.py
```

## Windows

### Docker Desktop

1. 安装并启动 [Docker Desktop](https://www.docker.com/products/docker-desktop/)，安装时启用 WSL 2 backend。
2. 安装 Git，然后在 PowerShell 中执行：

```powershell
git clone "<仓库地址>"
Set-Location BabelDoc
```

3. 创建 Docker 需要使用的本地文件和目录：

```powershell
New-Item -ItemType File -Force .babeldoc_config.json, .babeldoc_history.json
New-Item -ItemType Directory -Force outputs
```

4. 如需启用 OIDC 登录，在项目根目录创建 `.env`：

```dotenv
AUTH_ENABLED=false
OIDC_ISSUER=<身份提供商地址>
OIDC_CLIENT_ID=
OIDC_CLIENT_SECRET=
APP_BASE_URL=http://localhost:7865
SESSION_SECRET=请替换为随机字符串
```

不启用认证时保持 `AUTH_ENABLED=false` 即可。

5. 构建并启动：

```powershell
docker compose up -d --build
docker compose ps
```

打开 <http://localhost:7865>，然后在“管理预设”中填写 API Key、Base URL 和模型名称。常用维护命令：

```powershell
docker compose logs -f babeldoc
docker compose down
git pull --ff-only
docker compose up -d --build --force-recreate
```

### 本地 Python

1. 安装 Python 3.10、3.11、3.12 或 3.13，推荐 Python 3.12，并在安装程序中勾选 **Add Python to PATH**。当前不支持 Python 3.14。
2. 在 PowerShell 中进入项目目录，创建虚拟环境并安装依赖：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. 启动应用：

```bat
start.bat
```

也可以直接双击 `start.bat`。脚本始终使用项目的 `.venv`，检查直接依赖是否匹配 `requirements.txt` 的固定版本；发现缺失或旧版本时自动安装修复，再执行 `pip check`、翻译/OCR 导入和实际界面构建检查，通过后才启动服务。

查看状态、日志、重启和停止：

```bat
start.bat start
start.bat status
start.bat logs
start.bat restart
start.bat stop
```

也可以直接前台运行：

```powershell
python babeldoc_translator.py
```

配置和翻译结果会保存在项目目录中的 `.babeldoc_config.json`、`.babeldoc_history.json` 和 `outputs/`。

Windows 本地运行不使用 Linux 专用的 `start.sh`。通过 `start.bat` 后台启动时使用 `start.bat stop` 停止；直接执行 `python babeldoc_translator.py` 时，在 PowerShell 窗口按 `Ctrl+C` 停止。

## 使用说明

上传 PDF 后选择目标语言和翻译预设即可开始任务。大型文档的处理时间取决于页数、文本量、模型服务速度和 API 限流情况。刷新页面不会终止后台任务，重新打开页面后仍可查看任务状态。

页面会显示当前阶段耗时、最近输出时间，以及模型响应警告和降级重试次数，方便判断任务是在持续处理还是需要调整模型设置。

## 配置与数据

首次打开页面后，在“管理预设”中保存 API Key、Base URL 和模型名称。配置与翻译结果保存在项目目录：

- `.babeldoc_config.json`：API 配置
- `.babeldoc_history.json`：历史任务记录
- `outputs/`：原文与译文 PDF

`.babeldoc_config.json` 包含 API Key，Key 仅经过简单编码存储，**不是加密**。这些文件已被 [.gitignore](.gitignore) 排除，请勿提交到 Git、上传网盘或分享给他人。备份或迁移实例时，请一并保存上述文件和目录。

认证由环境变量 `AUTH_ENABLED` 控制，默认关闭。启用时需配置任意兼容 OpenID Connect 的身份提供商，并填写 `OIDC_ISSUER`、`OIDC_CLIENT_ID`、`OIDC_CLIENT_SECRET`、`APP_BASE_URL` 和 `SESSION_SECRET`。`OIDC_ISSUER` 应指向身份提供商的 issuer 地址，应用会从其标准 `.well-known/openid-configuration` 端点发现认证配置。

身份提供商中的回调地址应设为 `${APP_BASE_URL}/auth/callback`；更新 `.env` 后需重新创建 Docker 容器以载入环境变量。实际域名只保存在未纳入 Git 的 `.env` 中。

## 故障排查

### Windows 启动时提示 Gradio 4.44 / Dataframe 参数不兼容

当前界面要求 `gradio==6.30.0`，历史表格使用的 `static_columns`、`show_search`、`pinned_columns` 等参数不能由 4.44 环境替代。旧启动脚本只检查模块能否导入，会复用已安装的旧 Gradio。

更新代码后，在 PowerShell 的项目目录中执行以下命令，启动脚本会修复项目虚拟环境的依赖：

```powershell
.\start.bat restart
```

手动修复、检查及前台启动时，明确使用同一个虚拟环境解释器：

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m babeldoc_app.runtime
.\.venv\Scripts\python.exe babeldoc_translator.py
```

如果安装失败，请先处理 pip 报告的 Python 版本、下载源或依赖冲突问题，再重试；保留项目固定的依赖版本。Docker 部署请按上文重新构建镜像。

### 翻译任务无响应

如果任务长时间停留在“段落翻译”：

1. 查看“最近输出”和“最近警告”。只要最近输出时间仍在更新，任务通常仍在处理。
2. 如果反复出现 `Unterminated string`、`Invalid control character` 或“输出过长/过短”，请降低翻译速度或更换 OpenAI 兼容模型。
3. Docker 用户可运行 `docker compose logs -f babeldoc` 查看日志；Windows 用户可运行 `start.bat logs`。
4. 确认任务无响应后，再从页面停止任务或重启服务。重启会中断未完成的翻译。

代码更新后，Docker 部署运行：

```bash
docker compose restart babeldoc
```

Windows 本地部署运行：

```bat
start.bat restart
```

## 目录说明

| 路径 | 说明 |
|---|---|
| `babeldoc_translator.py` | 主程序（Gradio 应用） |
| `Dockerfile` / `docker-compose.yml` | Docker 部署配置 |
| `start.sh` | 本地后台运行管理脚本 |
| `start.bat` | Windows 后台运行管理脚本 |
| `.babeldoc_config.json` | API 配置（含敏感信息，勿分享） |
| `.babeldoc_history.json` | 历史任务记录（含敏感信息，勿分享） |
| `outputs/` | 历史任务文件（原文/译文 PDF） |
| `cache/` | BabelDOC 运行时缓存（字体、模型等） |
