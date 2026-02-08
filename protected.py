from fastapi import APIRouter, Depends
from backend.auth import get_current_user

router = APIRouter(
    prefix="/protected",
    tags=["Protected"]
)


@router.get("/me")
def read_me(user=Depends(get_current_user)):
    return {
        "message": "You are authenticated",
        "user": user
    }
