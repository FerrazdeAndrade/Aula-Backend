from APP.repositories.user_repository import create_user, get_users

def create_user_service(user):
    return create_user(user.dict())

def get_users_service():
    return get_users()