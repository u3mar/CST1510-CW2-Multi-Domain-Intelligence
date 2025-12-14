import bcrypt
from database.db_manager import DatabaseManager
from models.user import User


class AuthService:
    def __init__(self):
        self.db = DatabaseManager()

    def register(self, username: str, password: str, role: str) -> bool:
        # Check if user already exists
        if self.db.get_user(username):
            return False

        # Hash password
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        # Save user in database
        self.db.create_user(username, password_hash, role)
        return True

    def login(self, username: str, password: str):
        user_row = self.db.get_user(username)
        if user_row is None:
            return None

        stored_hash = user_row["password_hash"].encode("utf-8")

        if bcrypt.checkpw(password.encode("utf-8"), stored_hash):
            return User(
                username=user_row["username"],
                password_hash=user_row["password_hash"],
                role=user_row["role"]
            )

        return None


