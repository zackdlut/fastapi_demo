from app.repository.user_repo import get_user_from_db, create_user_in_db, delete_user_from_db
from app.models.user import User

def get_user(user_id: int):
    user = get_user_from_db(user_id)
    return {"id": user["id"], "name": user["name"]}

def create_user(user: User):
    user = create_user_in_db(user)
    return {"id": user["id"], "name": user["name"]}

def delete_user(user_id: int):
    user = delete_user_from_db(user_id)
    return {"id": user["id"], "name": user["name"]}