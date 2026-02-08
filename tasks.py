from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import SessionLocal
from backend.models import Task, Startup
from backend.schemas import TaskCreate
from backend.auth import get_current_user

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

# ---------------- DB Dependency ----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- CREATE TASK ----------------
@router.post("/create/{startup_id}")
def create_task(
    startup_id: int,
    data: TaskCreate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # 🔒 Role check
    if user["role"] != "founder":
        raise HTTPException(
            status_code=403,
            detail="Only founders can create tasks"
        )

    startup = db.query(Startup).filter(Startup.id == startup_id).first()
    if not startup:
        raise HTTPException(status_code=404, detail="Startup not found")

    # 🔒 Ownership check
    if startup.owner_id != user["user_id"]:
        raise HTTPException(status_code=403, detail="Not allowed")

    task = Task(
        title=data.title,
        description=data.description,
        startup_id=startup_id,
        assigned_to=data.assigned_to,
        status="todo"
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task

# ---------------- LIST TASKS ----------------
@router.get("/startup/{startup_id}")
def list_tasks(
    startup_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    tasks = db.query(Task).filter(Task.startup_id == startup_id).all()
    return tasks

# ---------------- UPDATE TASK STATUS ----------------
@router.patch("/{task_id}/status")
def update_task_status(
    task_id: int,
    status: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    # 🔒 Only assigned member can update
    if task.assigned_to != user["user_id"]:
        raise HTTPException(status_code=403, detail="Not your task")

    task.status = status
    db.commit()

    return {"message": "Task updated", "status": status}
