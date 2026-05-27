#Используется Python 3.8 (инициализация)
FROM python:3.8-slim

#Рабочая директория
WORKDIR /app

#Зависимости из файла
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#Копирует код приложения
COPY . .

#Открытие порта
EXPOSE 5000

#Запуск приложения
CMD ["python", "app.py"]