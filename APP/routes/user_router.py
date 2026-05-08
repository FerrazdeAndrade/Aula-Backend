from fastapi import APIRouter
from APP.schemas.user_schema import UserSchema
from APP.services.user_service import (
    create_user_service,
    get_users_service
)

router = APIRouter()

@router.post("/users")
def create_user(user: UserSchema):

    user_id = create_user_service(user)

    return {
        "message": "Usuário criado",
        "id": user_id
    }

@router.get("/users")
def get_users():

    return get_users_service()