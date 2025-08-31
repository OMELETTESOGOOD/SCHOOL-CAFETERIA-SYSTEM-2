##School Cafeteria System

A simple command-line cafeteria management system built with Python and SQLite.
It manages students, teachers, meals, and food inventory while enforcing cafeteria rules.

##Features

- Students must pay before eating (except one unpaid student for testing)

 Teachers can eat without payment

- Users choose from a menu of meals

- System automatically updates inventory after each meal

- Orders are recorded in the database

##Project Structure
SCHOOL-CAFETERIA-SYSTEM/
├── main.py              
├── schema.sql           
├── DB/
│   └── list.db          
├── models/             
│   ├── __init__.py
│   ├── user.py
│   ├── menu.py
│   ├── inventory.py
│   └── order.py
├── repositories/      
│   ├── __init__.py
│   ├── user_repository.py
│   ├── menu_repository.py
│   ├── inventory_repository.py
│   └── order_repository.py
│   ├──README.md

##Database Design

Tables included:

Users – students (IDs 1–25) & teachers (IDs 26–30)

Field: id, name, role, has_paid

Menu – list of meals

Field: id, name

Inventory – stock per meal

Field: menu_id, quantity

Orders – records who ate what

Field: id, user_id, menu_id, timestamp
    
##Usage

Enter your ID number (1–30)

Students: 1–25 (only student 24 has not paid)

Teachers: 26–30 (always allowed)

If allowed, you’ll see the menu:

1. Rice & beans
2. Burger
3. Ugali & beef
4. Matoke
5. Rice & fish


Choose a meal → inventory decreases → order saved.

 Example Run
Enter your ID number (1-30): 1
Welcome Peter! Please choose a meal:
1. Rice & beans
2. Burger
3. Ugali & beef
4. Matoke
5. Rice & fish
Enter menu number: 2
Here is your Burger.
Here is what remains in the inventory: 74

 How It Works

main.py → starts the program and handles flow

repositories/ → talk to the SQLite database

models/ → define data objects like User, Menu




👨‍💻 Author

Developed by Marshel Macharia Mburu – Phase 3 Python/SQL Project


Video Presentation:https://www.loom.com/share/0e000b7a40ee4ee089b224ac4e4f3497?sid=dee0d291-ba49-4c30-9f25-f2df1a447744

Slides presentation:https://onedrive.live.com/personal/dc07c1cdfc224f0d/_layouts/15/doc2.aspx?resid=2b973d42-79f3-4be8-8321-4325972b8b09&cid=dc07c1cdfc224f0d&wdPreviousSession=b7015586-462d-40e5-be65-e10728bad753&wdNewAndOpenCt=1756638799263&wdo=4&wdOrigin=wacFileNew&wdTpl=blankNew&wdPreviousCorrelation=3357217f-1593-4b71-9b4f-a154aee7250f&action=editnew&wdnd=1