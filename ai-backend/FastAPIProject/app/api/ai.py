from fastapi import APIRouter, Header

from app.schemas.ai import AIChatRequest, AIChatResponse
from app.graphs.main_graph import MainGraph

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/chat", response_model=AIChatResponse)
async def chat(
    request: AIChatRequest,
    token: str = Header(..., alias="token")
):
    start = MainGraph().mainGraph()
    result = await start.ainvoke(
        {"message": request.message,
         "messages":[]},
        context={"token": token}
    )

    return AIChatResponse(replies=result["replies"])
