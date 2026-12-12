import requests
import os

# Папка, в которой лежит скрипт (generate_tests.py)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Адрес Ollama в Docker (порт проброшен на хост)
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:7b"

# Путь к файла относительно скрипта, а не терминала
PROMPT_FILE = os.path.join(BASE_DIR, "hm_3_prompt.txt")
OUTPUT_FILE = os.path.join(BASE_DIR, "test_jsonplaceholder.py")

# --- Чтение промпт из файла ---
with open(PROMPT_FILE, "r", encoding="utf-8") as f:
    prompt = f.read()

payload = {
    "model": "qwen2.5-coder:7b",
    "prompt": prompt,
    "stream": False,
    "options": {
        "temperature": 0.2  # Низкая температура = меньше "фантазии", больше точности
    }
}

print("Отправка запроса в Ollama...")
response = requests.post(OLLAMA_URL, json=payload, timeout=300)
response.raise_for_status()

generated_code = response.json()["response"]

# Сохранение в файл
with open("test_jsonplaceholder.py", "w", encoding="utf-8") as f:
    f.write(generated_code)

# --- Убираем markdown-обёртки, если модель их добавила ---
if generated_code.strip().startswith("```"):
    lines = generated_code.strip().splitlines()
    # Убираем первую строку (```python) и последнюю (```)
    lines = lines[1:]
    if lines and lines[-1].strip() == "```":
        lines = lines[:-1]
    generated_code = "\n".join(lines)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(generated_code)

print(f"Код сохранён в {OUTPUT_FILE}")
