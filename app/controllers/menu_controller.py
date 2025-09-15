from app.db.database import cursor, conn

def add_menu_item(item_name, price):
    cursor.execute("INSERT INTO menu (item_name, price) VALUES (?, ?)", (item_name, price))
    conn.commit()

def list_menu():
    cursor.execute("SELECT * FROM menu")
    return cursor.fetchall()
