import sys
import os

# Добавляем родительскую директорию в путь Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db.database import conn, cursor
from core.security import hash_data, verify_data
from models.client import User, Reader
import psycopg2
from datetime import datetime

def register_user(username, password, role='reader'):
    """
    Регистрация нового пользователя в системе
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return None
    
    try:
        # Хэшируем пароль
        password_hash = hash_data(password)
        
        # Вставляем пользователя в таблицу users
        cursor.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s) RETURNING id",
            (username, password_hash, role)
        )
        user_id = cursor.fetchone()[0]
        conn.commit()
        return User(user_id, username, role)
    except psycopg2.IntegrityError:
        if conn:
            conn.rollback()
        print(f"Пользователь с именем '{username}' уже существует")
        return None
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Ошибка при регистрации пользователя: {e}")
        return None


def authenticate_user(username, password):
    """
    Аутентификация пользователя
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return None
    
    try:
        cursor.execute(
            "SELECT id, username, password_hash, role FROM users WHERE username = %s",
            (username,)
        )
        user_data = cursor.fetchone()
        
        if user_data and verify_data(password, user_data[2]):
            return User(user_data[0], user_data[1], user_data[3])
        else:
            print("Неверное имя пользователя или пароль")
            return None
    except Exception as e:
        print(f"Ошибка при аутентификации: {e}")
        return None


def register_reader(user_id, ticket_number, last_name, first_name, middle_name, 
                   birth_date, address, workplace_study, phone):
    """
    Регистрация читателя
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


def get_user_by_id(user_id):
    """
    Получение пользователя по ID
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return None
    
    try:
        cursor.execute(
            "SELECT id, username, role FROM users WHERE id = %s",
            (user_id,)
        )
        user_data = cursor.fetchone()
        if user_data:
            return User(user_data[0], user_data[1], user_data[2])
        return None
    except Exception as e:
        print(f"Ошибка при получении пользователя: {e}")
        return None


def get_reader_by_user_id(user_id):
    """
    Получение читателя по ID пользователя
    """
    # Проверяем, что подключение к базе данных успешно
    if conn is None or cursor is None:
        print("Ошибка подключения к базе данных")
        return None
    
    try:
        cursor.execute(
            """SELECT id, user_id, ticket_number, last_name, first_name, middle_name,
               birth_date, address, workplace_study, phone FROM readers WHERE user_id = %s""",
            (user_id,)
        )
        reader_data = cursor.fetchone()
        if reader_data:
            return Reader(reader_data[0], reader_data[1], reader_data[2], reader_data[3], 
                         reader_data[4], reader_data[5], reader_data[6], reader_data[7], 
                         reader_data[8], reader_data[9])
        return None
    except Exception as e:
        print(f"Ошибка при получении читателя: {e}")
        return None