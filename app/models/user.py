class User:
    def __init__(self, username, email, password, user_id=None, role="user", is_active=True):
        self.username = username
        self.email = email
        self.password = password
        self.user_id = user_id
        self.role = role
        self.is_active = is_active

    def greet(self):
        return f"{self.user_id} | {self.username} | {self.email} | {self.password} | {self.role} | {self.is_active}"
