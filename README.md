# 🚀 EduManagement 智能学习辅助系统

> 一个基于 Spring Boot 4 + Vue 3 的教务管理系统，包含 FastAPI 智能助手和手写的阿里云 OSS Spring Boot Starter 🧩
>
> Java 业务后端、Python AI 后端、前端页面和部署配置都在这个仓库里 🙌
>
> ℹ️ **后端代码均为本人独立实现**；前端页面由 AI 辅助生成，仅用于演示接口的完整调用链路。

## 📖 这是什么

一套面向教师的教务管理后台：能管部门、管员工、管班级、管学生、看统计报表、传文件，还带登录认证和操作日志。

- 🏫 **Java 业务后端** 提供教务管理接口和登录认证
- 🤖 **Python AI 后端** 将自然语言指令转成对 Java 业务接口的调用
- 🖥️ **前端页面** 包含 Vue 3 管理界面和独立构建的 AI 聊天助手
- 📦 **自定义 Starter** 按 Spring Boot 规范封装 OSS 上传，供主项目使用

## 🗂️ 仓库结构

| 目录 | 说明 |
| --- | --- |
| `tlias-web-management/` | 🏫 主项目：部门、员工、班级、学生、报表、文件上传、登录认证、操作日志 |
| `ai-backend/FastAPIProject/` | 🤖 FastAPI AI 后端，包含 LangGraph 工作流、Agent 和 Java 接口客户端 |
| `frontend/dist/` | 🖥️ 原管理界面的 Vue 3 构建产物 |
| `frontend/ai-assistant/` | 💬 独立的 Vue 3 AI 助手源码与构建配置 |
| `nginx-1.22.0-web/` | 🌐 Windows 本机管理页面和 v6 代理配置 |
| `aliyun-oss-spring-boot-autoconfigure/` | 📦 自定义 Starter 的自动配置模块 |
| `aliyun-oss-boot-starter/` | 🎁 自定义 Starter 的门面模块 |
| `sql/` | 🗄️ 数据库脚本 |
| `docker/` | 🐳 部署配置：`Dockerfile`、`docker-compose.yml`、`nginx.conf` |

## 🛠️ 技术栈

| 分类 | 技术 |
| --- | --- |
| 语言 / 框架 | ☕ Java 25、Spring Boot 4、Spring MVC |
| 持久层 | 🗃️ MyBatis、PageHelper 分页插件、MySQL 8 |
| 认证 | 🔐 JWT（jjwt）、HandlerInterceptor、ThreadLocal、令牌滑动续期 |
| 切面 | ✂️ Spring AOP + 自定义注解 |
| 日志 | 📝 Logback、操作日志落库 |
| 缓存 | ⚡ Redis（验证码存储、班级列表缓存，Jackson 序列化） |
| 组件封装 | 🧩 自定义 Spring Boot Starter（阿里云 OSS） |
| AI 服务 | 🤖 Python 3.13+、FastAPI、LangChain、LangGraph、DeepSeek |
| 前端（演示用） | 🖥️ Vue 3、Vue Router、Pinia、Element Plus、Axios、ECharts、Vite（🤖 AI 辅助生成） |
| 部署与运维 | 🐧 Linux、🐳 Docker、Docker Compose、Nginx |

## ✨ 业务模块

- 🏢 **部门管理**：列表查询、新增、修改、删除
- 👨‍💼 **员工管理**：分页 + 条件查询、新增（含工作经历批量保存）、修改、批量删除、员工下拉列表
- 🏫 **班级管理**：查询、新增、修改、删除（删除前校验班级下是否仍有学生）
- 🎓 **学生管理**：分页查询、新增、修改、删除、违纪扣分
- 📊 **报表统计**：员工职位分布、员工性别分布、班级学生人数（ECharts 图表）
- ☁️ **文件上传**：上传至阿里云 OSS，返回可访问 URL
- 🔐 **账号密码登录**：登录签发 JWT，拦截器校验令牌，`ThreadLocal` 保存当前登录人
- 🔁 **Token 自动续期**：剩余有效期低于阈值时签发新令牌，经响应头下发，前端无感替换
- 📱 **验证码登录**：手机号获取验证码（Redis 存 5 分钟），校验通过后签发 JWT
- ⚡ **数据缓存**：班级列表查询结果缓存进 Redis，含空值防穿透、写操作自动失效
- 📝 **操作日志**：`@LogOperation` 注解 + AOP 环绕通知，自动记录操作人、类名、方法名、参数、返回值与耗时
- 🧯 **统一响应与异常**：统一 `Result` 返回体、全局异常处理器、三个自定义业务异常

## 💡 核心亮点

1. 🔐 **无状态登录认证**：基于 JWT 实现，配合拦截器保障接口安全，令牌失效统一返回 401。
2. 📝 **操作日志审计**：基于 AOP 环绕通知拦截标注了 `@LogOperation` 的方法，自动记录操作人、耗时等字段并落库。
3. 🧩 **自定义组件封装**：按 Spring Boot 自动配置规范实现了阿里云 OSS 上传组件，拆分为 `autoconfigure` 与 `starter` 两个模块，主项目只需引入依赖即可使用。
4. 🖥️ **前后端分离部署**：前端（AI 辅助生成）由 Nginx 托管在 80 端口，后端运行在 8080，通过反向代理打通，无需处理跨域。
5. 🐳 **容器化部署**：使用 Docker Compose 一键编排前端、后端与 MySQL 三个服务。

## 🚀 快速体验

### v6.1 AI 助手（Windows 本地）

1. 按[业务后端运行说明](tlias-web-management/README.md)准备 MySQL、Redis 并启动 Java 服务，端口为 `8080`。
2. 在 `ai-backend/FastAPIProject` 中配置环境变量 `DEEPSEEK_API_KEY`，也可以写入该目录下的本机 `.env`。使用 `uv` 安装依赖并启动 FastAPI。

   ```powershell
   uv sync --locked
   uv run uvicorn main:app --host 127.0.0.1 --port 8001
   ```

3. 在 `frontend/ai-assistant` 中安装依赖并构建助手。Node.js 版本需满足 Vite 的要求（20.19+ 的 20.x，或 22.12+）。

   ```powershell
   npm.cmd ci
   npm.cmd run build
   ```

4. 将支持 `http_sub_module` 的 Windows Nginx 可执行文件放在 `nginx-1.22.0-web` 目录，在该目录运行 `./nginx.exe -t` 检查配置，再运行 `./nginx.exe` 启动。如果 Nginx 已在运行，使用 `./nginx.exe -s reload` 加载配置。
5. 打开 [http://localhost:90/](http://localhost:90/)，使用现有账号登录，点击管理页面右下角的助手。验证多轮对话时，先发送「查询员工【姓名】的信息」，等助手询问查询条件后，在同一对话回复「全部吧」。

Windows Nginx 将 `/api/` 转发到 Java `8080`，将 `/ai/chat` 转发到 FastAPI `8001`。Python 通过当前用户的 `token` 请求头调用 Java 接口。模型密钥和 Python 虚拟环境保存在本机。

### Docker Compose 基础管理系统

| 地址 | 说明 |
| --- | --- |
| `http://localhost/login` | 🖥️ 前端登录页 |
| `http://localhost:8080` | 🔌 后端接口（除 `/login` 外均需请求头携带 `token`） |

> 🔑 登录账号需与数据库 `emp` 表中的 `username` / `password` 一致。

## 🔨 构建

三个 Java Maven 模块存在依赖关系，需要依次构建。

```bash
# 1️⃣ 自动配置模块
cd aliyun-oss-spring-boot-autoconfigure
mvn clean install -DskipTests

# 2️⃣ 门面模块
cd ../aliyun-oss-boot-starter
mvn clean install -DskipTests

# 3️⃣ 主项目
cd ../tlias-web-management
mvn clean package -DskipTests
```

🖥️ 原管理页面 `frontend/dist` 已预构建。AI 助手通过 `frontend/ai-assistant` 独立构建，生成的 JS 和 CSS 由 Windows Nginx 加载。

## 📚 文档导航

- 🏃 主项目的本地运行与部署说明：[`tlias-web-management/README.md`](tlias-web-management/README.md)
- 💬 AI 助手的构建与验证说明 [frontend/ai-assistant/README.md](frontend/ai-assistant/README.md)
- 🧩 自定义 Starter 的使用说明：[`aliyun-oss-boot-starter/README.md`](aliyun-oss-boot-starter/README.md)
- 🐳 部署配置：[`docker/`](docker/)
- 🗄️ 数据库脚本：[`sql/tlias.sql`](sql/tlias.sql)

## 📦 版本记录

### 🎮 v1.0 · 2026-11-05 · 首个完整版本

**✨ 新增**

- 🏫 部门 / 员工 / 班级 / 学生 / 报表统计 / 文件上传 六大业务模块
- 🔐 JWT 登录认证 + 拦截器 + `ThreadLocal` 保存当前登录人
- 📝 AOP 操作日志自动落库
- 🧩 自定义阿里云 OSS Starter（`autoconfigure` + `starter` 双模块）
- 🐳 Docker Compose 部署（MySQL + 后端 + Nginx）
- 🖥️ 前端演示页面 + 接口联调

---

### 🎮 v2.0 · 2026-11-08 · 手机验证码登录

**✨ 新增**

- 📱 手机号 + 验证码登录接口：`POST /login/verification`（获取验证码）、`POST /login/phone`（校验并签发 token）
- ⚡ 引入 Redis 存储验证码：5 分钟过期、校验通过即删除（防重放）
- 🖥️ 登录页新增「验证码登录」入口，跳转到独立的验证码登录页（复用原样式，布局保持一致）

**🐛 修复**

- 拦截器未放行 `/login/**`，两个登录接口被 401 拦截
- `String.equals(Integer)` 类型不匹配，验证码永远校验失败

---

### 🎮 v3.0 · 2026-11-09 · 缓存与令牌续期

**✨ 新增**

- ⚡ 班级列表加入 Redis 缓存：先查缓存，未命中再查数据库并回填
- 🛡️ 缓存穿透防护：查不到数据时写入空值标记（`"empty"`，短过期），避免反复打库
- 🔄 缓存一致性：新增 / 修改 / 删除班级后清除列表缓存，保证查询能看到最新数据
- 👀 游客只读模式：班级列表与员工下拉接口免登录可访问（按 `GET` + 路径双重判断）
- 🔁 Token 滑动续期：剩余有效期低于阈值时自动签发新令牌，经响应头 `newToken` 下发，前端自动替换本地令牌

---

### 🎮 v3.1 · 2026-11-11 · 缓存击穿与互斥锁实践

**📚 学习与实践**

- 🔒 基于 Redis `SETNX` 实现互斥锁，解决热点 key 失效瞬间的缓存击穿
- 🔗 完整链路：查缓存 → 抢锁（带 TTL）→ 双重检查 → 查库回填 → `finally` 释放 → 兜底不查库
- 🛡️ 兜底策略：重试耗尽时直接返回「系统繁忙」，宁可报错也不放行打数据库，避免锁失去意义

**📝 说明**

- 本项目班级列表并发量低，暂不满足缓存击穿的触发条件，**互斥锁默认未启用**
- 有锁版本以注释形式保留在 `ClazzServiceImpl`，与无锁版本并列，作为方案对比与学习记录
- 适用场景：热点数据 + 高并发；普通业务直接查库 + 缓存即可

---

### 🎮 v3.2 · 2026-11-11 · 缓存雪崩防护

**✨ 新增**

- 🎲 缓存 TTL 加入随机抖动：`30 分钟 + 0~299 秒`，避免大批 key 在同一时刻集体失效
- ⚡ 随机数改用 `ThreadLocalRandom`，线程安全且无额外对象开销

**📝 说明**

- 缓存雪崩的成因：大量 key 设置了相同的过期时间，同一时刻集体失效，请求全部涌向数据库
- 解法要点：**打散过期时间**，每个 key 落在不同的时间点过期；更严格的场景还可以配合「多级缓存」或「熔断降级」

---

### 🎮 v4.0 · 2026-11-11 · 缓存工具类重构

**🔧 重构**

- 将班级查询中的内联缓存代码抽成通用工具类 `CacheClient`
- 泛型 `<R>` + `Supplier<R>` 回调：调用方只需传入「缓存 key」和「查库逻辑」
- 工具类不再依赖 `PageResult` / `PageHelper`，可复用于分页列表、单个对象、统计结果等任意场景
- 空值防穿透（`"empty"` 标记）统一收敛到工具类内部处理
- `ClazzServiceImpl` 的分页逻辑保留在调用方，通过 lambda 传入

**📝 说明**

- 设计取舍：缓存工具只负责「读缓存 → 未命中加载 → 写回」这条通用链路，**不感知业务类型**
- 分页、`PageHelper` 等场景相关的细节留在调用方，避免工具类被某一类业务绑死

---

### 🎮 v5 · 2026-11-12 · WebSocket 违纪通知

**✨ 新增**

- 🔔 基于 WebSocket 实现学生违纪实时通知：`/disciplinaryNotice/{masterId}`
- 📨 **在线直推**：班主任在线时，违纪消息实时推送到前端并弹出提示
- 💾 **离线补偿**：班主任不在线时消息落库，上线后自动补推未读消息
- 🗑️ **阅后即焚**：推送成功后删除记录，避免重复推送
- 🖥️ 前端自动接入：登录后自动建立连接，断线 5 秒自动重连，消息以左上角浮层提示

**🔧 技术点**

- `@ServerEndpoint` + `ServerEndpointExporter` 注册 WebSocket 端点
- WebSocket 端点实例不归 Spring 管理，依赖通过**静态字段 + setter 注入**
- `ConcurrentHashMap<String, Session>` 维护在线连接，key 为班主任 id

**📝 说明**

- 设计目标：解决「老师不知道学生违纪」的问题，而非单纯做在线推送
- 在线 + 离线两条路径覆盖了实际使用场景：下课没人盯着屏幕，消息也不能丢

---

### 🎮 v5.1 · 2026-11-13 · WebSocket 安全加固

**🔒 安全**

- 🔐 WebSocket 握手阶段校验 JWT：拒绝空 token、过期、伪造的连接
- 🚫 **防身份冒充**：校验 URL 中的 id 与 token 内的 id 是否一致，拦截水平越权
- 🧯 异常分类处理：`NoTokenException` 单独提示，其余 JWT 异常统一兜底并记录日志
- 🔗 路径参数由 `{id},{token}` 调整为 `{id}/{token}`（JSR-356 路径变量只支持 `/` 分隔）
- 🖥️ 前端连接时自动携带 token，无 token 时不发起连接

**📝 说明**

- 背景：`@ServerEndpoint` 不经过 Spring MVC 的 `HandlerInterceptor`，HTTP 层的登录校验对 WebSocket 完全无效
- 风险类型：属于 OWASP API 安全风险中的「对象级授权失效」（BOLA / IDOR）
- 验证方式：用自己的合法 token 连接他人 id，会被立即拒绝并记录告警日志

---

### 🎮 v6 · 2026-11-28 · AI 智能管理助手

**✨ 新增**

- 🤖 FastAPI Agent 支持用自然语言查询和管理员工、班级、部门、学生，以及查询和添加学生违纪记录。LangGraph 可将一条指令分配给多个业务 Agent。
- 🔌 Java 新增员工、班级、部门和学生的查询接口，供 AI 助手按条件查找业务数据。
- 💬 管理页面右下角新增悬浮助手，支持快捷示例、消息气泡、多条回复、加载和错误提示、键盘发送以及清空聊天。
- 🔐 AI 请求复用当前用户的登录令牌。聊天记录保留在页面内存中，退出登录或切换账号时清除。FastAPI 独立处理每条消息。

**🐛 修复**

- 🌐 Windows Nginx 为入口 HTML 禁用旧缓存验证，避免浏览器继续使用缺少助手入口的页面。代理保留 AI 服务停机和超时的状态码，供前端显示对应提示。

---

### 🎮 v6.1 · 2026-12-01 · AI 多轮对话与上下文理解

**✨ 新增**

- 💬 AI 结合会话历史判断最新一条消息的意图。例如，在员工查询中追问「全部吧」，助手可以接着查询全部员工。
- 🧵 同一对话复用 `thread_id`。LangGraph 使用内存 Checkpointer 保存消息历史，供意图识别和业务 Agent 读取。FastAPI 重启后会重新建立上下文。

**🐛 修复**

- 📝 接口只返回本轮生成的回复，避免上一轮的追问和本轮查询结果一起重复显示。


