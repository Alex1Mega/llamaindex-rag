## Технології
- LlamaIndex
- Ollama (Qwen 2.5 7B, Mistral)
- Hugging Face Embeddings
- Flask
- React
- Docker

## Завдання 3 SEC Chatbot
Чатбот для пошуку інформації та відповідей на запитання (приклад за річними фінансовими звітами компанії Uber). Використовує LlamaIndex, Ollama та RAG.
```
python sec_chatbot.py
```

## Завдання 4 Mistral Agent
Агент на базі Mistral, який використовує виклик функцій для виконання арифметичних операцій. Реалізовано функції додавання та множення чисел.
```
python function_agent.py
```

## Завдання 5 Fullstack App
Вебзастосунок для завантаження документів, пошуку інформації та отримання відповідей із відображенням використаних джерел. Backend реалізовано на Flask із використанням LlamaIndex, а frontend — на React.
Перейти до папки проєкту:
```
cd llama_index_starter_pack\flask_react
```

Запустити через Docker:
```
docker compose up --build
```

Після запуску відкрити у браузері: http://localhost:3000
Flask API доступний за адресою `http://localhost:5601`, а сервер LlamaIndex працює на порту `5602`.
Для зупинки: `Ctrl+C` у терміналі, або:
```
docker compose down
```