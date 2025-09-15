import sys
import os

# Добавляем родительскую директорию в путь Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db.database import conn, cursor
from models.client import Reader
import psycopg2

def register_reader(user_id, ticket_number, last_name, first_name, middle_name, 
                   birth_date, address, workplace_study, phone):
    """
    Регистрация нового читателя
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return None
    
    try:
        cursor.execute(
            """INSERT INTO readers (user_id, ticket_number, last_name, first_name, middle_name,
               birth_date, address, workplace_study, phone) 
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s) RETURNING id""",
            (user_id, ticket_number, last_name, first_name, middle_name,
             birth_date, address, workplace_study, phone)
        )
        reader_id = cursor.fetchone()[0]
        conn.commit()
        return Reader(reader_id, user_id, ticket_number, last_name, first_name, middle_name,
                      birth_date, address, workplace_study, phone)
    except psycopg2.IntegrityError:
        if conn:
            conn.rollback()
        print(f"Читатель с номером билета '{ticket_number}' уже существует")
        return None
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Ошибка при регистрации читателя: {e}")
        return None


def get_all_readers():
    """
    Получение всех читателей
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return []
    
    try:
        cursor.execute(
            """SELECT id, user_id, ticket_number, last_name, first_name, middle_name,
               birth_date, address, workplace_study, phone FROM readers"""
        )
        readers_data = cursor.fetchall()
        readers = []
        for reader_data in readers_data:
            readers.append(Reader(reader_data[0], reader_data[1], reader_data[2], reader_data[3], 
                                 reader_data[4], reader_data[5], reader_data[6], reader_data[7], 
                                 reader_data[8], reader_data[9]))
        return readers
    except Exception as e:
        print(f"Ошибка при получении читателей: {e}")
        return []


def get_reader_by_ticket_number(ticket_number):
    """
    Поиск читателя по номеру читательского билета
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return None
    
    try:
        cursor.execute(
            """SELECT id, user_id, ticket_number, last_name, first_name, middle_name,
               birth_date, address, workplace_study, phone FROM readers WHERE ticket_number = %s""",
            (ticket_number,)
        )
        reader_data = cursor.fetchone()
        if reader_data:
            return Reader(reader_data[0], reader_data[1], reader_data[2], reader_data[3], 
                         reader_data[4], reader_data[5], reader_data[6], reader_data[7], 
                         reader_data[8], reader_data[9])
        return None
    except Exception as e:
        print(f"Ошибка при поиске читателя: {e}")
        return None


def search_readers_by_name(search_term):
    """
    Поиск читателей по ФИО
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return []
    
    try:
        cursor.execute(
            """SELECT id, user_id, ticket_number, last_name, first_name, middle_name,
               birth_date, address, workplace_study, phone FROM readers 
               WHERE last_name ILIKE %s OR first_name ILIKE %s OR middle_name ILIKE %s""",
            (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%")
        )
        readers_data = cursor.fetchall()
        readers = []
        for reader_data in readers_data:
            readers.append(Reader(reader_data[0], reader_data[1], reader_data[2], reader_data[3], 
                                 reader_data[4], reader_data[5], reader_data[6], reader_data[7], 
                                 reader_data[8], reader_data[9]))
        return readers
    except Exception as e:
        print(f"Ошибка при поиске читателей: {e}")
        return []


def delete_reader_by_ticket_number(ticket_number):
    """
    Удаление читателя по номеру билета
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return False
    
    try:
        cursor.execute("DELETE FROM readers WHERE ticket_number = %s", (ticket_number,))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Читатель с номером билета '{ticket_number}' удален")
            return True
        else:
            print(f"Читатель с номером билета '{ticket_number}' не найден")
            return False
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Ошибка при удалении читателя: {e}")
        return False