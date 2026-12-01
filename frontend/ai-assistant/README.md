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

打开 [本机 TLias](http://localhost:90/)，沿用现有登录流程，在管理页点击右下角的助手按钮。先发送「查询员工张三的信息」，收到回复后在同一对话里继续追问。选择「新建对话」可以开始另一段对话，也可以通过会话列表切回之前的对话。

前端按账号缓存会话列表、当前选中会话和显示的消息。刷新后可继续查看，退出登录时清除当前账号的缓存。「清空」会重置当前会话的消息和上下文编号。「删除对话」会移除选中的会话及其本地记录。

发送失败后，可以点击提示旁的「重试」再次发送原消息。重试沿用原会话和上下文编号。

连通会话需要 FastAPI 允许首轮请求省略 `thread_id`，并在每次成功响应中返回 `thread_id`。前端在续聊时发送本轮消息和该编号，认证令牌沿用系统登录状态并通过 `token` 请求头传递。
