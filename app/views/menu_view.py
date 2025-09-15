def show_menu(items):
    print("Меню:")
    for item in items:
        print(f"ID: {item[0]}, Блюдо: {item[1]}, Цена: {item[2]:.2f}")

def input_menu_item():
    item_name = input("Название блюда: ")
    price = float(input("Цена: "))
    return item_name, price
