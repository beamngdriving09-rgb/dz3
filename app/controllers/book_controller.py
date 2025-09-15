import sys
import os

# Добавляем родительскую директорию в путь Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db.database import conn, cursor
from models.client import Book, BookIssue
import psycopg2
from datetime import datetime, timedelta

def add_book(isbn, author, title, bbk, publisher, publication_place, 
             publication_year, page_count, total_copies=1):
    """
    Добавление новой книги в библиотеку
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return None
    
    try:
        cursor.execute(
            """INSERT INTO books (isbn, author, title, bbk, publisher, publication_place,
               publication_year, page_count, total_copies, available_copies) 
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s) RETURNING id""",
            (isbn, author, title, bbk, publisher, publication_place,
             publication_year, page_count, total_copies, total_copies)
        )
        book_id = cursor.fetchone()[0]
        conn.commit()
        return Book(book_id, isbn, author, title, bbk, publisher, publication_place,
                   publication_year, page_count, total_copies, total_copies)
    except psycopg2.IntegrityError:
        if conn:
            conn.rollback()
        print(f"Книга с ISBN '{isbn}' уже существует")
        return None
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Ошибка при добавлении книги: {e}")
        return None


def get_all_books():
    """
    Получение всех книг
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return []
    
    try:
        cursor.execute(
            """SELECT id, isbn, author, title, bbk, publisher, publication_place,
               publication_year, page_count, total_copies, available_copies FROM books"""
        )
        books_data = cursor.fetchall()
        books = []
        for book_data in books_data:
            books.append(Book(book_data[0], book_data[1], book_data[2], book_data[3], 
                             book_data[4], book_data[5], book_data[6], book_data[7], 
                             book_data[8], book_data[9], book_data[10]))
        return books
    except Exception as e:
        print(f"Ошибка при получении книг: {e}")
        return []


def get_book_by_isbn(isbn):
    """
    Поиск книги по ISBN
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return None
    
    try:
        cursor.execute(
            """SELECT id, isbn, author, title, bbk, publisher, publication_place,
               publication_year, page_count, total_copies, available_copies FROM books WHERE isbn = %s""",
            (isbn,)
        )
        book_data = cursor.fetchone()
        if book_data:
            return Book(book_data[0], book_data[1], book_data[2], book_data[3], 
                       book_data[4], book_data[5], book_data[6], book_data[7], 
                       book_data[8], book_data[9], book_data[10])
        return None
    except Exception as e:
        print(f"Ошибка при поиске книги: {e}")
        return None


def search_books_by_author_or_title(search_term):
    """
    Поиск книг по фрагментам ФИО автора или названия
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return []
    
    try:
        cursor.execute(
            """SELECT id, isbn, author, title, bbk, publisher, publication_place,
               publication_year, page_count, total_copies, available_copies FROM books 
               WHERE author ILIKE %s OR title ILIKE %s""",
            (f"%{search_term}%", f"%{search_term}%")
        )
        books_data = cursor.fetchall()
        books = []
        for book_data in books_data:
            books.append(Book(book_data[0], book_data[1], book_data[2], book_data[3], 
                             book_data[4], book_data[5], book_data[6], book_data[7], 
                             book_data[8], book_data[9], book_data[10]))
        return books
    except Exception as e:
        print(f"Ошибка при поиске книг: {e}")
        return []


def delete_book_by_isbn(isbn):
    """
    Удаление книги по ISBN
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return False
    
    try:
        cursor.execute("DELETE FROM books WHERE isbn = %s", (isbn,))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Книга с ISBN '{isbn}' удалена")
            return True
        else:
            print(f"Книга с ISBN '{isbn}' не найдена")
            return False
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Ошибка при удалении книги: {e}")
        return False


def issue_book(reader_id, book_id, days=14):
    """
    Регистрация выдачи экземпляра книги читателю
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return None
    
    try:
        # Проверяем наличие свободных экземпляров
        cursor.execute("SELECT available_copies FROM books WHERE id = %s", (book_id,))
        book_data = cursor.fetchone()
        
        if not book_data or book_data[0] <= 0:
            print("Нет свободных экземпляров книги")
            return False
        
        # Регистрируем выдачу книги
        issue_date = datetime.now().date()
        expected_return_date = issue_date + timedelta(days=days)
        
        cursor.execute(
            """INSERT INTO book_issues (reader_id, book_id, issue_date, expected_return_date) 
               VALUES (%s, %s, %s, %s) RETURNING id""",
            (reader_id, book_id, issue_date, expected_return_date)
        )
        issue_id = cursor.fetchone()[0]
        
        # Уменьшаем количество доступных экземпляров
        cursor.execute(
            "UPDATE books SET available_copies = available_copies - 1 WHERE id = %s",
            (book_id,)
        )
        
        conn.commit()
        return BookIssue(issue_id, reader_id, book_id, issue_date, None, expected_return_date)
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Ошибка при выдаче книги: {e}")
        return None


def return_book(issue_id):
    """
    Регистрация приема экземпляра книги от читателя
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return False
    
    try:
        # Получаем информацию о выдаче
        cursor.execute(
            """SELECT book_id FROM book_issues WHERE id = %s AND return_date IS NULL""",
            (issue_id,)
        )
        issue_data = cursor.fetchone()
        
        if not issue_data:
            print("Запись о выдаче не найдена или книга уже возвращена")
            return False
        
        # Регистрируем возврат книги
        return_date = datetime.now().date()
        cursor.execute(
            "UPDATE book_issues SET return_date = %s WHERE id = %s",
            (return_date, issue_id)
        )
        
        # Увеличиваем количество доступных экземпляров
        cursor.execute(
            "UPDATE books SET available_copies = available_copies + 1 WHERE id = %s",
            (issue_data[0],)
        )
        
        conn.commit()
        print("Книга успешно возвращена")
        return True
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Ошибка при возврате книги: {e}")
        return False


def get_books_issued_to_reader(reader_id):
    """
    Получение книг, выданных читателю
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return []
    
    try:
        cursor.execute(
            """SELECT bi.id, bi.reader_id, bi.book_id, bi.issue_date, bi.return_date, bi.expected_return_date,
                      b.title, b.isbn
               FROM book_issues bi
               JOIN books b ON bi.book_id = b.id
               WHERE bi.reader_id = %s""",
            (reader_id,)
        )
        issues_data = cursor.fetchall()
        issues = []
        for issue_data in issues_data:
            issue = {
                'id': issue_data[0],
                'reader_id': issue_data[1],
                'book_id': issue_data[2],
                'issue_date': issue_data[3],
                'return_date': issue_data[4],
                'expected_return_date': issue_data[5],
                'book_title': issue_data[6],
                'book_isbn': issue_data[7]
            }
            issues.append(issue)
        return issues
    except Exception as e:
        print(f"Ошибка при получении выданных книг: {e}")
        return []