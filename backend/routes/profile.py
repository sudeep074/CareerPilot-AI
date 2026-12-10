
from fastapi import APIRouter, Depends

from models import User
from services.auth import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["User Profile"]
)


@router.get("/me")
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "message": "Profile fetched successfully",
        "user": {
            "id": current_user.id,
            "full_name": current_user.full_name,
            "email": current_user.email
        }
    }
