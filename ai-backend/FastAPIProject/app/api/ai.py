import hashlib
from uuid import uuid4

from fastapi import APIRouter, Header
from langchain_core.messages import HumanMessage
from app.schemas.ai import AIChatRequest, AIChatResponse
from app.graphs.main_graph import MainGraph
from langgraph.checkpoint.memory import InMemorySaver

router = APIRouter(prefix="/ai", tags=["AI"])
checkpointer = InMemorySaver()
start = MainGraph().mainGraph(checkpointer)

@router.post("/chat", response_model=AIChatResponse)
async def chat(
    request: AIChatRequest,
    token: str = Header(..., alias="token")
):
    # 前端使用的会话ID
    thread_id = request.thread_id or str(uuid4())

    # 根据当前登录凭证生成标识
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    # Checkpointer 内部使用的会话ID
    checkpoint_id = f"{token_hash}:{thread_id}"

    result = await start.ainvoke(
        {"message": request.message,
         "messages":[HumanMessage(content=request.message)]},
        config={
            "configurable": {
                "thread_id": checkpoint_id
            }
        },
        context={"token": token}
    )

    return AIChatResponse(
        replies=result["replies"],
        thread_id=thread_id
    )
