from fastapi import FastAPI
from app.routes.task_routes import router as task_router

app = FastAPI(title="AI Task Helper API")

app.include_router(task_router)


@app.get("/")
def home():
    return {"message": "AI Task Helper API is running"}
