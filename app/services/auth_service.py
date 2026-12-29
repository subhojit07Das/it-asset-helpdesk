from app.models.user import User

def login(users, email, password):
    for user in users:
        if user.email == email and user.password == password and user.is_active:
            return user

    return None
