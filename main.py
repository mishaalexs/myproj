from openai import OpenAI

# Перенаправляем клиент OpenAI на локальный адрес Ollama
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # Ключ не нужен, но параметр обязателен для SDK
)

response = client.chat.completions.create(
    model="qwen2.5:7b",  # Укажите то имя модели, которую скачали в Ollama
    messages=[
        {
            "role": "system",
            "content": "Ты лаконичный и точный ассистент-разработчик."
        },
        {
            "role": "user",
            "content": "Привет! Объясни в двух предложениях, что такое LLM API."
        }
    ],
    temperature=0.7
)

print("=" * 40)
print("Ответ локальной нейросети:")
print(response.choices[0].message.content)
print("=" * 40)