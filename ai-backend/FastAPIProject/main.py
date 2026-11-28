from fastapi import FastAPI, Header, HTTPException
from app.api.ai import router as ai_router
app = FastAPI()

app.include_router(ai_router)

