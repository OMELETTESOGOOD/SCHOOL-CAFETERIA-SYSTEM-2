DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS menu;
DROP TABLE IF EXISTS inventory;
DROP TABLE IF EXISTS orders;

CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    role TEXT NOT NULL, -- 'student' or 'teacher'
    has_paid BOOLEAN DEFAULT 1
);

CREATE TABLE menu (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE inventory (
    id INTEGER PRIMARY KEY,
    menu_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(menu_id) REFERENCES menu(id)
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    menu_id INTEGER,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(menu_id) REFERENCES menu(id)
);
