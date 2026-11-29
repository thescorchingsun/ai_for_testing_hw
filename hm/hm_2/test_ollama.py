import ollama

# Отправляем простой запрос модели
response = ollama.chat(model='llama3.1:latest', messages=[
    {
        'role': 'user',
        'content': 'Напиши одно предложение: что такое тестирование ПО?'
    }
])

# Печатаем ответ
print(response['message']['content'])