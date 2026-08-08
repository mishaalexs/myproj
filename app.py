#new project
import json

raw_response = """
[
    {"chunk_id": 1, "text": "RAG использует внешнюю базу знаний.", "score": 0.92},
    {"chunk_id": 2, "text": "Docker изолирует приложения.", "score": 0.35},
    {"chunk_id": 3, "text": "Векторный поиск ищет текст по смыслу.", "score": 0.85}
]
"""

chunks = json.loads(raw_response)
relevant_texts = []

for item in chunks:
    if item["score"] >= 0.8:
        relevant_texts.append(item["text"])

print(relevant_texts)
