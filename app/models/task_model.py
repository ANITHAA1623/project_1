from pydantic import BaseModel
from typing import List


class TaskRequest(BaseModel):
    task: str


class TaskResponse(BaseModel):
    objective: str
    steps: List[str]
    estimated_time: str
    tips: List[str]











