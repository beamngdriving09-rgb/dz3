def show_orders(orders):
    print("Заказы:")
    for order in orders:
        print(f"ID: {order[0]}, Клиент: {order[1]}, Дата: {order[2]}, Сумма: {order[3]:.2f}")

def input_order_data():
    client_id = int(input("Введите ID клиента: "))
    items = []
    while True:
        menu_id = int(input("Введите ID блюда (0 для завершения): "))
        if menu_id == 0:
            break
        quantity = int(input("Количество: "))
        items.append((menu_id, quantity))
    return client_id, items
