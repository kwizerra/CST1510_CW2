import bcrypt

class User:
    def __init__(self,id,username, password_hash, role):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.role = role

    def check_password(self,password):
        """True if the password matches the stored hash."""
        return bcrypt.checkpw(password.encode("utf-8"), self.password_hash.encode("utf-8"))

    def is_admin(self):
        """True if a user's role is admin"""
        return self.role == "admin"