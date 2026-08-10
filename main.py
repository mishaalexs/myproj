import os
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()

env_name = os.getenv("ENVIRONMENT", "Неизвестное окружение")
api_key = os.getenv("API_KEY", "Ключ не найден")

print("=" * 40)
print(f"🚀 Скрипт запущен в среде: {env_name}")
print(f"🔑 API Key: {api_key}")
print("=" * 40)