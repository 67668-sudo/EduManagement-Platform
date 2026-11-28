# TLias AI 助手

助手是独立的 Vue 3 项目。Windows Nginx 在返回管理系统 HTML 时加载助手的脚本和样式，并将同源的 `POST /ai/chat` 转发至 `127.0.0.1:8001`。系统原有 Java 请求继续使用 `/api/`。

## 本机启动

在 `frontend/ai-assistant` 中安装依赖并构建助手。

```powershell
npm.cmd ci
npm.cmd run build
```

启动 Java 服务（`127.0.0.1:8080`）。在 FastAPI 项目的根目录启动 AI 服务。

```powershell
uv run uvicorn main:app --host 127.0.0.1 --port 8001
```

在 `nginx-1.22.0-web` 中运行 `./nginx.exe -t` 检查配置，再运行 `./nginx.exe` 启动。如果该 Nginx 已经运行，执行 `./nginx.exe -s reload` 加载配置。

## 验证

打开 [本机 TLias](http://localhost:90/)，通过现有流程登录。在管理页点击右下角的助手按钮，可先发送一条员工查询，例如「查询员工张三的信息」。切换管理页时聊天记录会保留。清空聊天或退出后重新登录，助手将从欢迎页开始。每条请求由 FastAPI 独立处理。
