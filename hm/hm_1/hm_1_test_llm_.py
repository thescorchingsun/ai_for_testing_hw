# Реализация простой LLM-модели на Python 3 для предсказания следующего слова
# Цель:
# В этом ДЗ вам нужно реализовать простую LLM-модель на Python 3 и обучить её на подготовленном датасете для предсказания следующего слова.
# Вариант 1.
# Вам нужно:
# Написать функцию, которая обучит LLM-модель предсказывать пропущенное слово. Обучить модель необходимо по частоте встречающихся слов.

небольшой недочёт: строка self.train_data = data находится внутри цикла for sentence in data, хотя логичнее присвоить
её один раз после цикла. На результат это не влияет, но так код будет чище. Также можно попробовать привести слова
к нижнему регистру и сделать выбор при одинаковой частоте детерминированным, чтобы предсказание было стабильным.

from collections import defaultdict

# 1.  ОПИСАНИЕ КЛАССА (методы и атрибуты)
class TestLLM:

    def __init__(self):  # коструктор
        self.ngram_counts: defaultdict[str, defaultdict[str, int]] = defaultdict(lambda: defaultdict(int))
        self.train_data: list[str] = []

    def train(self, data: list[str]) -> None:  # метод обучения
        for sentence in data:
            words = sentence.split()
            for i in range(len(words) - 1):
                current_word = words[i]
                next_word = words[i + 1]
                self.ngram_counts[current_word][next_word] += 1
            self.train_data = data

    def predict_next_word(self, start_word: str) -> str:  # метод предсказания
        if start_word not in self.ngram_counts:
            return "Слово не найдено в обучающей выборке."
        next_words: defaultdict[str, int] = self.ngram_counts[start_word]
        if not next_words:
            return "Нет данных для предсказания."
        most_frequent: str = max(next_words, key=next_words.get)
        return most_frequent

# 2. ИСПОЛНЯЕМАЯ ЧАСТЬ (вне класса, отступ 0)
if __name__ == "__main__":
    data: list[str] = [
        "кот спит на диване",
        "кот ест рыбу",
        "кот играет с мячом",
        "кот спит на окне",
        "кот гуляет по улице",
        "кот ест молоко",
        "кот играет с мышкой",
        "кот спит в коробке",
        "кот смотрит в окно",
        "кот гуляет в парке"
    ]

# Создаем объект
test_llm_model: TestLLM = TestLLM()

# Обучаем модель
test_llm_model.train(data)

# Предсказываем
test_word: str = "кот"
prediction_word: str = test_llm_model.predict_next_word(test_word)

print(f"Входное слово: '{test_word}'")
print(f"Предсказанное следующее слово: '{prediction_word}'")
