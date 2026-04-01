from users.schemas import CreateUser


def create_user(user: CreateUser) -> dict:
    user_dict = user.model_dump()
    return user_dict
