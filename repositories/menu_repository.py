import sqlite3
from models.menu import Menu

DB_PATH = "DB/list.db"

class MenuRepository:
    @staticmethod
    def get_all_menu():
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT id, name FROM menu")
        rows = cursor.fetchall()
        conn.close()
        return [Menu(*row) for row in rows]
