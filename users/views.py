#TODO здесь будут view-функции
from fastapi import APIRouter

from users.schemas import CreateUser
from users import crud
router = APIRouter(prefix = "/users",tags=["создание пользователя"])

@router.post("/")
def create_user(user_new:CreateUser):
    return crud.create_user(user_in=user_new)