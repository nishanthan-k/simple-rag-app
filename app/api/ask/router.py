from fastapi import APIRouter
from app.api.ask.service import Ask
from app.api.ask.schema import AskRequest
from app.core.response import ApiResponse

router = APIRouter()

@router.post("/")
async def ask(payload: AskRequest):
  resp = await Ask(payload.prompt)
  return ApiResponse.success_response("LLM responded to your query", data=resp.content)
