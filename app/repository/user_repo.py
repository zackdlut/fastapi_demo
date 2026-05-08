from app.models.user import User


def get_user_from_db(user_id: int):
    # 模拟数据库
    return {"id": user_id, "name": "Zack"}

def create_user_in_db(user: User):
    # 模拟数据库
    return {"id": user.id, "name": user.name}

def delete_user_from_db(user_id: int):
    # 模拟数据库
    return {"id": user_id, "name": "deleted"}