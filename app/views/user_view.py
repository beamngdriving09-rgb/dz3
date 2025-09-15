import sys
import os

# Добавляем родительскую директорию в путь Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def show_login_menu():
    """
    Отображение меню авторизации
    """
    print("\n=== МЕНЮ АВТОРИЗАЦИИ ===")
    print("1. Вход в систему")
    print("2. Регистрация")
    print("3. Выход")
    return input("Выберите действие: ")


def input_login_data():
    """
    Ввод данных для входа
    """
    print("\n--- ВХОД В СИСТЕМУ ---")
    username = input("Имя пользователя: ")
    password = input("Пароль: ")
    return username, password


def input_registration_data():
    """
    Ввод данных для регистрации
    """
    print("\n--- РЕГИСТРАЦИЯ ---")
    username = input("Имя пользователя: ")
    password = input("Пароль: ")
    print("Выберите роль:")
    print("1. Читатель")
    print("2. Библиотекарь")
    print("3. Администратор")
    role_choice = input("Ваш выбор: ")
    
    roles = {'1': 'reader', '2': 'librarian', '3': 'admin'}
    role = roles.get(role_choice, 'reader')
    
    return username, password, role


def input_reader_data():
    """
    Ввод данных читателя
    """
    print("\n--- РЕГИСТРАЦИЯ ЧИТАТЕЛЯ ---")
    ticket_number = input("Номер читательского билета (формат «ANNNN-YY»): ")
    last_name = input("Фамилия: ")
    first_name = input("Имя: ")
    middle_name = input("Отчество: ")
    birth_date = input("Дата рождения (ГГГГ-ММ-ДД): ")
    address = input("Адрес проживания: ")
    workplace_study = input("Место работы/учебы: ")
    phone = input("Контактный телефон: ")
    return ticket_number, last_name, first_name, middle_name, birth_date, address, workplace_study, phone


def show_user_menu(user):
    """
    Отображение меню пользователя в зависимости от роли
    """
    print(f"\n=== ДОБРО ПОЖАЛОВАТЬ, {user.username.upper()} ({user.role.upper()}) ===")
    
    if user.role == 'reader':
        print("1. Просмотр всех книг")
        print("2. Поиск книги по ISBN")
        print("3. Поиск книги по автору/названию")
        print("4. Мои книги")
        print("5. Выход")
        return input("Выберите действие: ")
    
    elif user.role == 'librarian':
        print("1. Просмотр всех книг")
        print("2. Добавить книгу")
        print("3. Удалить книгу")
        print("4. Поиск книги по ISBN")
        print("5. Поиск книги по автору/названию")
        print("6. Просмотр всех читателей")
        print("7. Регистрация читателя")
        print("8. Поиск читателя по номеру билета")
        print("9. Поиск читателя по ФИО")
        print("10. Выдача книги")
        print("11. Возврат книги")
        print("12. Выход")
        return input("Выберите действие: ")
    
    elif user.role == 'admin':
        print("1. Просмотр всех книг")
        print("2. Добавить книгу")
        print("3. Удалить книгу")
        print("4. Поиск книги по ISBN")
        print("5. Поиск книги по автору/названию")
        print("6. Просмотр всех читателей")
        print("7. Регистрация читателя")
        print("8. Удалить читателя")
        print("9. Поиск читателя по номеру билета")
        print("10. Поиск читателя по ФИО")
        print("11. Выдача книги")
        print("12. Возврат книги")
        print("13. Выход")
        return input("Выберите действие: ")


def show_books(books):
    """
    Отображение списка книг
    """
    if not books:
        print("Книги не найдены")
        return
    
    print("\n--- СПИСОК КНИГ ---")
    for i, book in enumerate(books, 1):
        print(f"{i}. {book.title}")
        print(f"   Автор: {book.author}")
        print(f"   ISBN: {book.isbn}")
        print(f"   Год издания: {book.publication_year}")
        print(f"   Доступно: {book.available_copies}/{book.total_copies}")
        print()


def show_book_details(book):
    """
    Отображение детальной информации о книге
    """
    if not book:
        print("Книга не найдена")
        return
    
    print("\n--- ИНФОРМАЦИЯ О КНИГЕ ---")
    print(f"Название: {book.title}")
    print(f"Автор: {book.author}")
    print(f"ISBN: {book.isbn}")
    print(f"ББК: {book.bbk}")
    print(f"Издательство: {book.publisher}")
    print(f"Место издания: {book.publication_place}")
    print(f"Год издания: {book.publication_year}")
    print(f"Количество страниц: {book.page_count}")
    print(f"Всего экземпляров: {book.total_copies}")
    print(f"Доступно экземпляров: {book.available_copies}")


def show_readers(readers):
    """
    Отображение списка читателей
    """
    if not readers:
        print("Читатели не найдены")
        return
    
    print("\n--- СПИСОК ЧИТАТЕЛЕЙ ---")
    for i, reader in enumerate(readers, 1):
        print(f"{i}. {reader.last_name} {reader.first_name} {reader.middle_name}")
        print(f"   Номер билета: {reader.ticket_number}")
        print()


def show_reader_details(reader):
    """
    Отображение детальной информации о читателе
    """
    if not reader:
        print("Читатель не найден")
        return
    
    print("\n--- ИНФОРМАЦИЯ О ЧИТАТЕЛЕ ---")
    print(f"Номер билета: {reader.ticket_number}")
    print(f"ФИО: {reader.last_name} {reader.first_name} {reader.middle_name}")
    print(f"Дата рождения: {reader.birth_date}")
    print(f"Адрес: {reader.address}")
    print(f"Место работы/учебы: {reader.workplace_study}")
    print(f"Телефон: {reader.phone}")


def input_book_data():
    """
    Ввод данных книги
    """
    print("\n--- ДОБАВЛЕНИЕ КНИГИ ---")
    isbn = input("ISBN: ")
    author = input("Автор: ")
    title = input("Название: ")
    bbk = input("ББК: ")
    publisher = input("Издательство: ")
    publication_place = input("Место издания: ")
    publication_year = int(input("Год издания: "))
    page_count = int(input("Количество страниц: "))
    total_copies = int(input("Количество экземпляров: "))
    return isbn, author, title, bbk, publisher, publication_place, publication_year, page_count, total_copies


def input_book_search():
    """
    Ввод данных для поиска книги
    """
    search_term = input("Введите ISBN или фрагмент названия/автора: ")
    return search_term


def input_reader_search():
    """
    Ввод данных для поиска читателя
    """
    search_term = input("Введите номер билета или фрагмент ФИО: ")
    return search_term


def input_issue_book_data():
    """
    Ввод данных для выдачи книги
    """
    print("\n--- ВЫДАЧА КНИГИ ---")
    reader_id = int(input("ID читателя: "))
    book_id = int(input("ID книги: "))
    days = int(input("Срок выдачи (дней, по умолчанию 14): ") or "14")
    return reader_id, book_id, days


def input_return_book_data():
    """
    Ввод данных для возврата книги
    """
    print("\n--- ВОЗВРАТ КНИГИ ---")
    issue_id = int(input("ID записи о выдаче: "))
    return issue_id