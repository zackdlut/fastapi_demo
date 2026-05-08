from fastapi import APIRouter
from app.service.user_service import (
    get_user as svc_get_user,
    create_user as svc_create_user,
    delete_user as svc_delete_user,
)
from app.models.user import User

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/{user_id}")
async def read_user(user_id: int):
    return svc_get_user(user_id)

# create a new user
@router.post("/")
async def create_user(user: User):
    return svc_create_user(user)

# delete a user
@router.delete("/{user_id}")
async def delete_user(user_id: int):
    return svc_delete_user(user_id)