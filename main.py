import os
from config import API_KEY

def main():
    print("Проект запущен!")
    # Используем API ключ
    if API_KEY:
        print("API ключ загружен")
    else:
        print("API ключ не найден")

if __name__ == "__main__":
    main()
