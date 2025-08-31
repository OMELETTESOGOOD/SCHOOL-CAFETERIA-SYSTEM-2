import sqlite3
from repositories.user_repository import UserRepository
from repositories.menu_repository import MenuRepository
from repositories.inventory_repository import InventoryRepository
from repositories.order_repository import OrderRepository

DB_PATH = "DB/list.db"

def initialize_db():
    conn = sqlite3.connect(DB_PATH)
    with open("schema.sql") as f:
        conn.executescript(f.read())
    cursor = conn.cursor()

    # users (students 1-25, teachers 26-30)
    students = [
        (i, name, "student", 1 if i != 24 else 0)
        for i, name in enumerate([
            "Peter","Ruth","James","Precious","Philip","Hoan","Thomas",
            "Gakua","Leon","Margaret","Simon","Cindy",
            "Paul","Shiro","Owen","Atieno","Njeri","Luke","Mark",
            "Kian","Mitchelle","Plato","Nicole","Stella","Pauline"
        ], start=1)
    ]
    teachers = [
        (i, name, "teacher", 1)
        for i, name in enumerate(["Mburu","Macharia","Otieno","Kipkirui","Zaxis"], start=26)
    ]
    cursor.executemany("INSERT INTO users (id, name, role, has_paid) VALUES (?, ?, ?, ?)", students + teachers)

    # menu
    meals = ["Rice & beans","Burger","Ugali & beef","Matoke","Rice & fish"]
    cursor.executemany("INSERT INTO menu (name) VALUES (?)", [(meal,) for meal in meals])

    # inventory (75 each)
    cursor.executemany("INSERT INTO inventory (menu_id, quantity) VALUES (?, ?)", [(i, 75) for i in range(1, 6)])

    conn.commit()
    conn.close()


def main():
    initialize_db()

    user_id = int(input("Enter your ID number (1-30): "))
    user = UserRepository.get_user_by_id(user_id)

    if not user:
        print("User not found.")
        return

    if user.role == "student" and not user.has_paid:
        print(f"Sorry {user.name}, you can't be allowed to eat.")
        return

    print(f"Welcome {user.name}! Please choose a meal:")
    menu = MenuRepository.get_all_menu()
    for item in menu:
        print(f"{item.id}. {item.name}")

    choice = int(input("Enter menu number: "))
    inventory_item = InventoryRepository.get_inventory_item(choice)

    if inventory_item and inventory_item.quantity > 0:
        InventoryRepository.update_inventory(choice)
        OrderRepository.create_order(user.id, choice)
        updated_item = InventoryRepository.get_inventory_item(choice)
        print(f"Here is your {menu[choice-1].name}.")
        print(f"Here is what remains in the inventory: {updated_item.quantity}")
    else:
        print("Sorry, that meal is out of stock.")

if __name__ == "__main__":
    main()
