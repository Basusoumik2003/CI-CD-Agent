from fastapi import APIRouter
from pydantic import BaseModel
from app.services.analyzer_service import analyze_project

router = APIRouter()

class AnalyzeRequest(BaseModel):
    path: str

@router.post("/")
def analyze(req: AnalyzeRequest):
    result = analyze_project(req.path)
    return result
