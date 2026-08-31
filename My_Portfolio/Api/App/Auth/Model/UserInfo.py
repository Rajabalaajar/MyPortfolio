class UserInfo:
    def __init__(self, username: str, email: str, first_name: str = None, last_name: str = None,role: str = None):
        self.username = username
        self.email = email
        self.first_name = first_name
        self.last_name = last_name
        self.role = role
