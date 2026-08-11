from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

# Инициализируем историю сообщений
messages = [
    {
        "role": "system",
        "content": "Ты точный и лаконичный ассистент-разработчик. Отвечай на русском языке."
    }
]

print("💬 Итерактивный чат запущен (наберите 'exit' для выхода)\n" + "=" * 50)

while True:
    user_input = input("\nВы: ")
    if user_input.lower().strip() in ["exit", "quit"]:
        print("Завершение работы.")
        break

    # 1. Добавляем вопрос пользователя в историю
    messages.append({"role": "user", "content": user_input})

    # 2. Отправляем ВСЮ историю в API
    response = client.chat.completions.create(
        model="qwen2.5:7b",
        messages=messages,
        temperature=0.3
    )

    answer = response.choices[0].message.content
    print(f"\nAI: {answer}")

    # 3. Сохраняем ответ модели в историю для следующих вопросов
    messages.append({"role": "assistant", "content": answer})