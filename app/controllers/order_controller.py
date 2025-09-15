from app.db.database import cursor, conn


def create_order(client_id, items):
    total_price = 0
    for item_id, quantity in items:
        cursor.execute("SELECT price FROM menu WHERE id=?", (item_id,))
        price = cursor.fetchone()[0]
        total_price += price * quantity

    cursor.execute("INSERT INTO orders (client_id, total_price) VALUES (?, ?)",
                   (client_id, total_price))
    conn.commit()

    cursor.execute("SELECT id FROM orders WHERE client_id=? ORDER BY order_date DESC LIMIT 1",
                   (client_id,))
    order_id = cursor.fetchone()[0]

    for item_id, quantity in items:
        cursor.execute("INSERT INTO order_items (order_id, menu_id, quantity) VALUES (?, ?, ?)",
                       (order_id, item_id, quantity))
    conn.commit()


def list_orders():
    cursor.execute("""
        SELECT orders.id, clients.name, orders.order_date, orders.total_price
        FROM orders
        JOIN clients ON orders.client_id = clients.id
    """)
    return cursor.fetchall()
