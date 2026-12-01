from pydantic import BaseModel

# 接收前端发送的聊天请求
class AIChatRequest(BaseModel):
    message: str

    thread_id: str | None = None

# 返回给前端的聊天响应
class AIChatResponse(BaseModel):
    replies: list[str]
    thread_id: str


