from fastapi import APIRouter
from pydantic import BaseModel
from app.services.generator_service import generate_pipeline_for_project

router = APIRouter()

class GenerateRequest(BaseModel):
    path: str
    platform: str = "gitlab"  # or "github" or "jenkins"

@router.post("/")
def generate(req: GenerateRequest):
    pipeline_text = generate_pipeline_for_project(req.path, req.platform)
    return {"pipeline": pipeline_text}
