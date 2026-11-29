#Генерация тестовой документации с использованием LLM

# Дана форма регистрации пользователя с полями:
# ввод имени пользователя;
# ввод пароля;
# поле ввода подтверждения пароля;
# кнопка «Зарегистрировать».
#
# Написать скрипт на Python 3 с использованием Ollama для генерации 5 сценариев тестирования в формате Markdown.
#
# Требования к скрипту:
# Необходимо, чтобы были как негативные сценарии, так и позитивные.
# Количество генерируемых сценариев должно передаваться скрипту как аргумент запуска.

# 1. Настраиваем парсер аргументов командной строки
import argparse
import ollama
import pathlib

parser = argparse.ArgumentParser(description='Генерация тестовых сценариев для формы регистрации.')
parser.add_argument(
    '--count',
    type=int,
    default=5,
    help='Количество генерируемых сценариев (по умолчанию 5)'
)
args = parser.parse_args()

# 2. Читаем промпт из файла
current_dir = pathlib.Path(__file__).parent
prompt_path = current_dir / 'hm_2_prompt.txt'

with open(prompt_path, 'r', encoding='utf-8') as file:
    prompt_template = file.read()

# 3. Подставляем количество сценариев в плейсхолдер {count}
final_prompt = prompt_template.format(count=args.count)

print(f"Отправляем запрос к модели на генерацию {args.count} сценариев.")

# 3. Отправляем запрос в Ollama
try:
    response = ollama.chat(model='llama3.1:latest', messages=[
        {
            'role': 'user',
            'content': final_prompt
        }
    ])

# 4. Выводим результат
    print("\n--- Результат ---\n")
    print(response['message']['content'])

# 5. Сохраняем результат в отдельный файл
    output_path = current_dir / 'hm_2_test_cases.md'
    with open(output_path, 'w', encoding='utf-8') as f:
         f.write(response['message']['content'])

except Exception as e:
    print(f"Произошла ошибка при обращении к Ollama: {e}")