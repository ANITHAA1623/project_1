from fastapi import APIRouter, HTTPException
from app.models.task_model import TaskRequest, TaskResponse
from app.services.groq_service import generate_plan

router = APIRouter()


@router.post("/generate-plan", response_model=TaskResponse)
def create_plan(request: TaskRequest):
    try:
        result = generate_plan(request.task)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
def health():
    return {"status": "ok"}
