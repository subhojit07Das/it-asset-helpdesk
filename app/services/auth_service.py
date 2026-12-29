from app.models.user import User


def login(users, email, password):
    for user in users:
        if user.email == email and user.password == password and user.is_active:
            return user

    return None

if __name__ == "__main__":
    users = [User("Test", "test@example.com", "test@123")]

    print(login(users, "test@example.com", "test@123"))
    print(login(users, "test@example.com", "wrong"))
