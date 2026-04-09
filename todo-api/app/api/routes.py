from fastapi import APIRouter
from app.services.task_service import TaskService

router = APIRouter()
service = TaskService()


@router.get("/")
def root():
    return {"message": "API работает"}


@router.get("/tasks")
def get_tasks():
    return service.get_tasks()


@router.post("/tasks")
def create_task(task: dict):
    return service.create_task(task)
