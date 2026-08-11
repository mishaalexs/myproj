from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

response = client.chat.completions.create(
    model="qwen2.5:7b",  # Попробуй 3b для скорости или оставь qwen2.5:7b
    messages=[
        {
            "role": "system",
            "content": "Ты русскоязычный ассистент-разработчик. Отвечай исключительно на русском языке, без использования других языков."
        },
        {
            "role": "user",
            "content": "Объясни в двух предложениях, что такое LLM API."
        }
    ],
    temperature=0.3  # Чем ниже температура, тем точнее модель держится инструкции
)

print(response.choices[0].message.content)