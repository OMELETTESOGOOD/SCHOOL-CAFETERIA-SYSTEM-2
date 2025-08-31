import sqlite3
from models.order import Order

DB_PATH = "DB/list.db"

class OrderRepository:
    @staticmethod
    def create_order(user_id, menu_id):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO orders (user_id, menu_id) VALUES (?, ?)", (user_id, menu_id))
        conn.commit()
        conn.close()
