import subprocess
import sys

CONTAINER_NAME = "ollama"
MODEL_NAME = "qwen2.5-coder:7b"


def run_command(command, description):
    """Вспомогательная функция для запуска команд и вывода статуса."""
    print(f"--- {description} ---")
    try:
        # check=True означает, что если команда вернет ошибку, скрипт упадет с исключением
        result = subprocess.run(command, shell=True, check=True, text=True, capture_output=True)
        if result.stdout.strip():
            print(result.stdout.strip())
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при выполнении: {command}")
        print(f"Код ошибки: {e.returncode}")
        print(f"Вывод ошибки:\n{e.stderr}")
        sys.exit(1)


def main():
    print("Проверка окружения Docker...")

    # 1. Проверка, запущен ли уже контейнер с именем 'ollama'
    try:
        # Ищем контейнер по имени. Если он есть, команда вернет его ID.
        subprocess.run(f"docker inspect -f '{{{{.State.Running}}}}' {CONTAINER_NAME}",
                       shell=True, check=True, capture_output=True, text=True)
        print(f"Контейнер '{CONTAINER_NAME}' уже существует.")

        # Проверка, запущен ли он. Если нет - запускаем.
        subprocess.run(f"docker start {CONTAINER_NAME}", shell=True, check=True, capture_output=True)
        print(f"Контейнер '{CONTAINER_NAME}' запущен.")

    except subprocess.CalledProcessError:
        # Если inspect вернул ошибку, значит контейнера нет. Создаем его.
        print(f"Контейнер '{CONTAINER_NAME}' не найден. Создаем новый...")
        run_command(
            f"docker run -d -v ollama:/root/.ollama -p 11434:11434 --name {CONTAINER_NAME} ollama/ollama",
            "Запуск нового контейнера Ollama"
        )

    # 2. Проверяем и скачиваем модель
    print(f"\nПроверка наличия модели '{MODEL_NAME}'...")
    # Команда ollama list показывает скачанные модели. Ищем в выводе нашу модель.
    result = subprocess.run(f"docker exec {CONTAINER_NAME} ollama list", shell=True, capture_output=True, text=True)

    if MODEL_NAME.split(':')[0] not in result.stdout:
        print(f"Модель '{MODEL_NAME}' не найдена. Начинаем скачивание (это может занять время)...")
        run_command(f"docker exec -it {CONTAINER_NAME} ollama pull {MODEL_NAME}", "Скачивание модели")
    else:
        print(f"Модель '{MODEL_NAME}' уже скачана.")

    print("\n Готово! Ollama запущена, модель доступна.")
    print("Теперь можно запускать генератор тестов: python hm/hm_3/generate_tests.py")


if __name__ == "__main__":
    main()
