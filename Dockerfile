# Використовуємо Python 3.12
FROM python:3.12-slim

# Встановлюємо робочу папку
WORKDIR /Vintonyuk

# Копіюємо файл із залежностями
COPY requirements.txt .

# Встановлюємо бібліотеки
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо весь наш код у контейнер
COPY . .

# Вказуємо команду запуску за замовчуванням
CMD ["python", "gtrans3.py"]