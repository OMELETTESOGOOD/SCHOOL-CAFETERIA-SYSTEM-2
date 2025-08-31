import sqlite3
from models.user import User

DB_PATH = "DB/list.db"

class UserRepository:
    @staticmethod
    def get_user_by_id(user_id):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, role, has_paid FROM users WHERE id=?", (user_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User(*row)
        return None
