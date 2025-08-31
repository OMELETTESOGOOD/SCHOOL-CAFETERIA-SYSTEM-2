import sqlite3
from models.inventory import Inventory

DB_PATH = "DB/list.db"

class InventoryRepository:
    @staticmethod
    def get_inventory_item(menu_id):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT id, menu_id, quantity FROM inventory WHERE menu_id=?", (menu_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Inventory(*row)
        return None

    @staticmethod
    def update_inventory(menu_id):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("UPDATE inventory SET quantity = quantity - 1 WHERE menu_id=? AND quantity > 0", (menu_id,))
        conn.commit()
        conn.close()
