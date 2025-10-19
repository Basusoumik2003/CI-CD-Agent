from fastapi import APIRouter
from pydantic import BaseModel
from app.services.debugger_service import debug_logs

router = APIRouter()

class DebugRequest(BaseModel):
    logs: str
    context: str = None

@router.post("/")
def debug(req: DebugRequest):
    suggestion = debug_logs(req.logs, req.context)
    return {"suggestion": suggestion}
