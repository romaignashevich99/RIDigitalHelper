FROM python:3.11-slim

# рабочая директория внутри контейнера
WORKDIR /app

# немного оптимизаций
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# сначала зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# потом весь код
COPY . .

# команда запуска бота
CMD ["python", "bot.py"]
