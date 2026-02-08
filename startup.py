from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import SessionLocal
from backend.models import Startup
from backend.schemas import StartupCreate
from backend.auth import get_current_user

router = APIRouter(
    prefix="/startup",
    tags=["Startup"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/create")
def create_startup(
    data: StartupCreate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # 🔒 Only founders can create startups
    if user.get("role") != "founder":
        raise HTTPException(status_code=403, detail="Only founders can create startups")

    existing = db.query(Startup).filter(Startup.name == data.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Startup already exists")

    startup = Startup(
        name=data.name,
        description=data.description,
        owner_id=user["user_id"]
    )

    db.add(startup)
    db.commit()
    db.refresh(startup)

    return startup
