import sys
import os

# Добавляем текущую директорию в путь Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from db.database import conn, cursor
from controllers.user_controller import register_user, authenticate_user, register_reader as reg_reader
from controllers.book_controller import (add_book, get_all_books, get_book_by_isbn, 
                                          search_books_by_author_or_title, delete_book_by_isbn,
                                          issue_book, return_book, get_books_issued_to_reader)
from controllers.reader_controller import (get_all_readers, get_reader_by_ticket_number, 
                                            search_readers_by_name, delete_reader_by_ticket_number,
                                            register_reader as reg_library_reader)
from views.user_view import (show_login_menu, input_login_data, input_registration_data,
                               input_reader_data, show_user_menu, show_books, show_book_details,
                               show_readers, show_reader_details, input_book_data, 
                               input_book_search, input_reader_search, input_issue_book_data,
                               input_return_book_data)

# Глобальные переменные для текущего пользователя
current_user = None
current_reader = None

def main():
    global current_user, current_reader
    
    # Проверяем, есть ли подключение к базе данных
    if conn is None or cursor is None:
        print("ПРЕДУПРЕЖДЕНИЕ: Нет подключения к базе данных. Приложение работает в демонстрационном режиме.")
        print("Для полноценной работы необходимо запустить PostgreSQL и настроить подключение в файле .env")
    
    while True:
        if not current_user:
            # Меню авторизации
            choice = show_login_menu()
            
            if choice == "1":
                # Вход в систему
                username, password = input_login_data()
                user = authenticate_user(username, password)
                if user:
                    current_user = user
                    print(f"Добро пожаловать, {user.username}!")
                    
                    # Если пользователь - читатель, получаем информацию о читателе
                    if user.role == 'reader':
                        from controllers.user_controller import get_reader_by_user_id
                        current_reader = get_reader_by_user_id(user.id)
                else:
                    print("Ошибка авторизации")
                    
            elif choice == "2":
                # Регистрация
                username, password, role = input_registration_data()
                user = register_user(username, password, role)
                if user:
                    current_user = user
                    print(f"Пользователь {username} успешно зарегистрирован!")
                    
                    # Если пользователь - читатель, регистрируем его как читателя
                    if role == 'reader':
                        ticket_number, last_name, first_name, middle_name, birth_date, address, workplace_study, phone = input_reader_data()
                        reader = reg_reader(user.id, ticket_number, last_name, first_name, middle_name, birth_date, address, workplace_study, phone)
                        if reader:
                            current_reader = reader
                            print("Читатель успешно зарегистрирован!")
                        else:
                            print("Ошибка регистрации читателя")
                else:
                    print("Ошибка регистрации пользователя")
                    
            elif choice == "3":
                print("До свидания!")
                break
            else:
                print("Неверный выбор")
        else:
            # Меню пользователя
            choice = show_user_menu(current_user)
            
            if current_user.role == 'reader':
                handle_reader_menu(choice)
            elif current_user.role == 'librarian':
                handle_librarian_menu(choice)
            elif current_user.role == 'admin':
                handle_admin_menu(choice)
            
            # Выход из аккаунта
            if choice in ['5', '12', '13']:  # Выход для разных ролей
                current_user = None
                current_reader = None
                print("Вы вышли из системы")


def handle_reader_menu(choice):
    """Обработка меню читателя"""
    global current_user, current_reader
    if choice == "1":
        # Просмотр всех книг
        books = get_all_books()
        show_books(books)
        
    elif choice == "2":
        # Поиск книги по ISBN
        isbn = input("Введите ISBN книги: ")
        book = get_book_by_isbn(isbn)
        show_book_details(book)
        
    elif choice == "3":
        # Поиск книги по автору/названию
        search_term = input("Введите фрагмент названия или автора: ")
        books = search_books_by_author_or_title(search_term)
        show_books(books)
        
    elif choice == "4":
        # Мои книги
        if current_reader:
            books = get_books_issued_to_reader(current_reader.id)
            if books:
                print("\n--- МОИ КНИГИ ---")
                for book in books:
                    print(f"Название: {book['book_title']}")
                    print(f"ISBN: {book['book_isbn']}")
                    print(f"Дата выдачи: {book['issue_date']}")
                    print(f"Дата возврата: {book['expected_return_date']}")
                    print()
            else:
                print("У вас нет выданных книг")
        else:
            print("Информация о читателе не найдена")
            
    elif choice == "5":
        # Выход
        return
    else:
        print("Неверный выбор")


def handle_librarian_menu(choice):
    """Обработка меню библиотекаря"""
    global current_user, current_reader
    if choice == "1":
        # Просмотр всех книг
        books = get_all_books()
        show_books(books)
        
    elif choice == "2":
        # Добавить книгу
        isbn, author, title, bbk, publisher, publication_place, publication_year, page_count, total_copies = input_book_data()
        book = add_book(isbn, author, title, bbk, publisher, publication_place, publication_year, page_count, total_copies)
        if book:
            print("Книга успешно добавлена!")
        else:
            print("Ошибка добавления книги")
            
    elif choice == "3":
        # Удалить книгу
        isbn = input("Введите ISBN книги для удаления: ")
        delete_book_by_isbn(isbn)
        
    elif choice == "4":
        # Поиск книги по ISBN
        isbn = input("Введите ISBN книги: ")
        book = get_book_by_isbn(isbn)
        show_book_details(book)
        
    elif choice == "5":
        # Поиск книги по автору/названию
        search_term = input_book_search()
        books = search_books_by_author_or_title(search_term)
        show_books(books)
        
    elif choice == "6":
        # Просмотр всех читателей
        readers = get_all_readers()
        show_readers(readers)
        
    elif choice == "7":
        # Регистрация читателя
        # Для библиотекаря нужно сначала создать пользователя, затем читателя
        print("Для регистрации читателя сначала создайте учетную запись пользователя")
        username = input("Имя пользователя: ")
        password = input("Пароль: ")
        user = register_user(username, password, 'reader')
        if user:
            ticket_number, last_name, first_name, middle_name, birth_date, address, workplace_study, phone = input_reader_data()
            reader = reg_library_reader(user.id, ticket_number, last_name, first_name, middle_name, birth_date, address, workplace_study, phone)
            if reader:
                print("Читатель успешно зарегистрирован!")
            else:
                print("Ошибка регистрации читателя")
        else:
            print("Ошибка создания учетной записи пользователя")
            
    elif choice == "8":
        # Поиск читателя по номеру билета
        ticket_number = input("Введите номер читательского билета: ")
        reader = get_reader_by_ticket_number(ticket_number)
        show_reader_details(reader)
        
    elif choice == "9":
        # Поиск читателя по ФИО
        search_term = input_reader_search()
        readers = search_readers_by_name(search_term)
        show_readers(readers)
        
    elif choice == "10":
        # Выдача книги
        reader_id, book_id, days = input_issue_book_data()
        issue = issue_book(reader_id, book_id, days)
        if issue:
            print("Книга успешно выдана!")
        else:
            print("Ошибка выдачи книги")
            
    elif choice == "11":
        # Возврат книги
        issue_id = input_return_book_data()
        if return_book(issue_id):
            print("Книга успешно возвращена!")
        else:
            print("Ошибка возврата книги")
            
    elif choice == "12":
        # Выход
        return
    else:
        print("Неверный выбор")


def handle_admin_menu(choice):
    """Обработка меню администратора"""
    global current_user, current_reader
    if choice == "1":
        # Просмотр всех книг
        books = get_all_books()
        show_books(books)
        
    elif choice == "2":
        # Добавить книгу
        isbn, author, title, bbk, publisher, publication_place, publication_year, page_count, total_copies = input_book_data()
        book = add_book(isbn, author, title, bbk, publisher, publication_place, publication_year, page_count, total_copies)
        if book:
            print("Книга успешно добавлена!")
        else:
            print("Ошибка добавления книги")
            
    elif choice == "3":
        # Удалить книгу
        isbn = input("Введите ISBN книги для удаления: ")
        delete_book_by_isbn(isbn)
        
    elif choice == "4":
        # Поиск книги по ISBN
        isbn = input("Введите ISBN книги: ")
        book = get_book_by_isbn(isbn)
        show_book_details(book)
        
    elif choice == "5":
        # Поиск книги по автору/названию
        search_term = input_book_search()
        books = search_books_by_author_or_title(search_term)
        show_books(books)
        
    elif choice == "6":
        # Просмотр всех читателей
        readers = get_all_readers()
        show_readers(readers)
        
    elif choice == "7":
        # Регистрация читателя
        # Для администратора нужно сначала создать пользователя, затем читателя
        print("Для регистрации читателя сначала создайте учетную запись пользователя")
        username = input("Имя пользователя: ")
        password = input("Пароль: ")
        user = register_user(username, password, 'reader')
        if user:
            ticket_number, last_name, first_name, middle_name, birth_date, address, workplace_study, phone = input_reader_data()
            reader = reg_library_reader(user.id, ticket_number, last_name, first_name, middle_name, birth_date, address, workplace_study, phone)
            if reader:
                print("Читатель успешно зарегистрирован!")
            else:
                print("Ошибка регистрации читателя")
        else:
            print("Ошибка создания учетной записи пользователя")
            
    elif choice == "8":
        # Удалить читателя
        ticket_number = input("Введите номер читательского билета для удаления: ")
        delete_reader_by_ticket_number(ticket_number)
        
    elif choice == "9":
        # Поиск читателя по номеру билета
        ticket_number = input("Введите номер читательского билета: ")
        reader = get_reader_by_ticket_number(ticket_number)
        show_reader_details(reader)
        
    elif choice == "10":
        # Поиск читателя по ФИО
        search_term = input_reader_search()
        readers = search_readers_by_name(search_term)
        show_readers(readers)
        
    elif choice == "11":
        # Выдача книги
        reader_id, book_id, days = input_issue_book_data()
        issue = issue_book(reader_id, book_id, days)
        if issue:
            print("Книга успешно выдана!")
        else:
            print("Ошибка выдачи книги")
            
    elif choice == "12":
        # Возврат книги
        issue_id = input_return_book_data()
        if return_book(issue_id):
            print("Книга успешно возвращена!")
        else:
            print("Ошибка возврата книги")
            
    elif choice == "13":
        # Выход
        return
    else:
        print("Неверный выбор")


if __name__ == "__main__":
    main()