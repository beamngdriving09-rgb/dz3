import psycopg2
import os
from dotenv import load_dotenv

load_dotenv() # загрузка из .env

def init_db():
    """
    Инициализация базы данных библиотеки
    """
    try:
        conn = psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASS"),
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT"))
        )
        cursor = conn.cursor()
        
        # Создание таблиц для библиотеки
        cursor.execute('''
            -- Таблица пользователей системы
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                username VARCHAR(255) UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role VARCHAR(50) NOT NULL, -- 'reader', 'librarian', 'admin'
                registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            -- Таблица читателей
            CREATE TABLE IF NOT EXISTS readers (
                id SERIAL PRIMARY KEY,
                user_id INTEGER REFERENCES users(id),
                ticket_number VARCHAR(20) UNIQUE NOT NULL, -- формат «ANNNN-YY»
                last_name VARCHAR(255) NOT NULL,
                first_name VARCHAR(255) NOT NULL,
                middle_name VARCHAR(255),
                birth_date DATE NOT NULL,
                address TEXT NOT NULL,
                workplace_study TEXT,
                phone VARCHAR(20)
            );

            -- Таблица книг
            CREATE TABLE IF NOT EXISTS books (
                id SERIAL PRIMARY KEY,
                isbn VARCHAR(20) UNIQUE NOT NULL,
                author TEXT NOT NULL,
                title TEXT NOT NULL,
                bbk VARCHAR(50), -- библиотечно-библиографическая классификация
                publisher TEXT,
                publication_place TEXT,
                publication_year INTEGER,
                page_count INTEGER,
                total_copies INTEGER DEFAULT 1,
                available_copies INTEGER DEFAULT 1
            );

            -- Таблица выдачи книг
            CREATE TABLE IF NOT EXISTS book_issues (
                id SERIAL PRIMARY KEY,
                reader_id INTEGER REFERENCES readers(id),
                book_id INTEGER REFERENCES books(id),
                issue_date DATE NOT NULL,
                return_date DATE,
                expected_return_date DATE NOT NULL
            );
        ''')
        
        conn.commit()
        print("База данных библиотеки инициализирована успешно!")
        return conn, cursor
    except psycopg2.Error as e:
        print(f"Ошибка инициализации базы данных: {e}")
        print("Приложение будет работать в демонстрационном режиме без базы данных")
        return None, None
    except Exception as e:
        print(f"Неожиданная ошибка при подключении к базе данных: {e}")
        print("Приложение будет работать в демонстрационном режиме без базы данных")
        return None, None

# Создание подключения и курсора
conn, cursor = init_db()
if conn and cursor:
    print("Можно продолжать работу")
else:
    print("Работа без подключения к базе данных")