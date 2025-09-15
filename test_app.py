import sys
import os

# Добавляем текущую директорию в путь Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Тестируем импорт модулей
try:
    from app.controllers.user_controller import register_user, authenticate_user
    print("Импорт user_controller успешен")
except Exception as e:
    print(f"Ошибка импорта user_controller: {e}")

try:
    from app.controllers.book_controller import add_book, get_all_books
    print("Импорт book_controller успешен")
except Exception as e:
    print(f"Ошибка импорта book_controller: {e}")

try:
    from app.controllers.reader_controller import get_all_readers
    print("Импорт reader_controller успешен")
except Exception as e:
    print(f"Ошибка импорта reader_controller: {e}")

try:
    from app.views.user_view import show_login_menu
    print("Импорт user_view успешен")
except Exception as e:
    print(f"Ошибка импорта user_view: {e}")

try:
    from app.models.client import User, Reader, Book, BookIssue
    print("Импорт models.client успешен")
except Exception as e:
    print(f"Ошибка импорта models.client: {e}")

try:
    from app.core.security import hash_data, verify_data
    print("Импорт core.security успешен")
except Exception as e:
    print(f"Ошибка импорта core.security: {e}")

print("Тест завершен")