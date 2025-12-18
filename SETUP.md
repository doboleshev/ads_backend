# Инструкция по быстрому запуску

## Локальный запуск

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Настройте базу данных PostgreSQL:
   - Создайте базу данных `ads_db`
   - Или измените настройки в `ads_project/settings.py`

3. Выполните миграции:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Создайте суперпользователя:
```bash
python manage.py createsuperuser
```

5. Запустите сервер:
```bash
python manage.py runserver
```

## Docker запуск

```bash
docker-compose up --build
```

## Запуск тестов

```bash
pytest
```

## Основные эндпоинты

- Swagger документация: http://localhost:8000/swagger/
- Регистрация: POST /users/register/
- Авторизация: POST /users/login/
- Список объявлений: GET /ads/
- Создание объявления: POST /ads/ (требуется авторизация)

## Примеры запросов

### Регистрация пользователя
```bash
curl -X POST http://localhost:8000/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "TestPass123!",
    "password_repeat": "TestPass123!",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "+1234567890"
  }'
```

### Авторизация
```bash
curl -X POST http://localhost:8000/users/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "TestPass123!"
  }'
```

### Создание объявления (с токеном)
```bash
curl -X POST http://localhost:8000/ads/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "title": "Продам велосипед",
    "price": 5000,
    "description": "Отличный велосипед в хорошем состоянии"
  }'
```
