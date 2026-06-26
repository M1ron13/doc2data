"""doc2data — извлечение структурированных данных из документа через локальную LLM (Ollama)."""
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
import ollama

# Windows-консоль по умолчанию не UTF-8 → кириллица в выводе превращается в кракозябры.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:7b")
HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# Схема полей, которые извлекаем. Подгони под свою задачу.
SCHEMA = {
    "title": "Заголовок/название документа",
    "date": "Дата документа (YYYY-MM-DD), если есть",
    "issuer": "Эмитент/организация, если упоминается",
    "summary": "Краткое содержание в 1-2 предложениях",
    "key_figures": "Список ключевых числовых показателей с названиями",
}


def read_document(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return path.read_text(encoding="utf-8", errors="ignore")


def extract(text: str) -> dict:
    client = ollama.Client(host=HOST)
    schema_desc = "\n".join(f"- {k}: {v}" for k, v in SCHEMA.items())
    prompt = (
        "Извлеки данные из документа строго в JSON по схеме ниже. "
        "Если поля нет — поставь null. Отвечай ТОЛЬКО валидным JSON.\n\n"
        f"Схема:\n{schema_desc}\n\n"
        f"Документ:\n{text[:12000]}"
    )
    resp = client.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        format="json",
        options={"temperature": 0},
    )
    return json.loads(resp["message"]["content"])


def main() -> int:
    if len(sys.argv) < 2:
        print("Использование: python main.py <путь_к_документу>")
        return 1
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"Файл не найден: {path}")
        return 1

    text = read_document(path)
    if not text.strip():
        print("Не удалось извлечь текст из документа.")
        return 1

    data = extract(text)
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
