# doc2data

Извлечение структурированных данных (JSON) из документов с помощью локальной LLM через **Ollama** (`qwen2.5:7b`).

## Возможности
- Чтение `.txt`, `.md`, `.pdf` (через `pypdf`)
- Извлечение полей по заданной JSON-схеме
- Полностью локально, без облачных API (замена GROQ-варианта из ноутбука)

## Установка
```powershell
cd C:\Users\a.yermekbayev\work-finder\doc2data
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Убедись, что Ollama запущен и модель скачана:
```powershell
ollama pull qwen2.5:7b
```

## Запуск
```powershell
python main.py path\to\document.pdf
```

## Конфигурация
Скопируй `.env.example` в `.env` и при необходимости поменяй модель/хост.
