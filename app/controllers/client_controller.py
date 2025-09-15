import psycopg2

from app.db.database import  conn,cursor
from app.core.security import verify_data,hash_data
def autorize_client(user_name:str,password:str)->tuple:
    """
    Авторизация
    :param user_name: имя пользователя
    :param password: пароль
    :return: Информация о найденном пользователе, None - в случае отсутствия
    """
    cursor.execute("SELECT * FROM client where username=%s",(user_name))
    result=cursor.fetchone()
    if result:
        client=verify_data(password, hash_data(password))
        return client
    else:
        return None

def registr_client(user_name:str,password:str,email:str,phone=None)->bool:
    """
    Регистрация клиента
    :param user_name:
    :param password:
    :param email:
    :param phone:
    :return:
    """
    try:
        password_hash=hash_data(password)
        if phone=="":
            phone=None
        cursor.execute("INSERT INTO clients (username, password_hash, phone, email) VALUES (%s, %s, %s, %s)",
            (user_name, password_hash, phone, email)        )
        conn.commit()
        return True
    except psycopg2.IntegrityError:
        conn.rollback()
        return False

def check_client(user_name:str,email_client:str)->bool:
    """
    Проверка существования клиента в БД
    :param user_name:
    :return:
    """

    cursor.execute("SELECT * FROM client where username=%s or email=%s", (user_name,email_client))
    result = cursor.fetchone()
    return result
