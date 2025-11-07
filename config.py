# ВНИМАНИЕ: Не коммитьте реальные ключи!
# Создайте файл .env с реальными ключами
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('API_KEY', 'your_actual_key_here')
API_URL = os.getenv('API_URL', 'https://api.example.com')
