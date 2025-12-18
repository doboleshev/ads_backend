# Backend для сайта объявлений

Django REST Framework приложение для управления объявлениями с системой авторизации, ролями пользователей и отзывами.

## Функционал

- ✅ Авторизация и аутентификация пользователей через JWT
- ✅ Распределение ролей (пользователь и администратор)
- ✅ Восстановление пароля через электронную почту
- ✅ CRUD операции для объявлений
- ✅ Отзывы под объявлениями
- ✅ Поиск объявлений по названию
- ✅ Пагинация (4 объявления на странице)
- ✅ Permissions для разных ролей

## Технологии

- Django 4.2.7
- Django REST Framework 3.14.0
- PostgreSQL
- JWT (djangorestframework-simplejwt)
- Swagger (drf-yasg)
- Docker & Docker Compose
- pytest для тестирования

## Установка и запуск

### Локальная установка

1. Клонируйте репозиторий или скопируйте файлы проекта

2. Создайте виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Настройте базу данных PostgreSQL:
   - Создайте базу данных `ads_db`
   - Обновите настройки в `ads_project/settings.py` или используйте переменные окружения

5. Выполните миграции:
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Создайте суперпользователя:
```bash
python manage.py createsuperuser
```

7. Запустите сервер:
```bash
python manage.py runserver
```

### Запуск через Docker

1. Убедитесь, что Docker и Docker Compose установлены

2. Запустите контейнеры:
```bash
docker-compose up --build
```

Приложение будет доступно по адресу `http://localhost:8000`

## API Endpoints

### Авторизация и пользователи

- `POST /users/register/` - Регистрация нового пользователя
- `POST /users/login/` - Авторизация (получение JWT токенов)
- `POST /users/token/refresh/` - Обновление access токена
- `GET /users/me/` - Получение информации о текущем пользователе
- `PATCH /users/me/` - Обновление профиля пользователя
- `POST /users/reset_password/` - Запрос на сброс пароля
- `POST /users/reset_password_confirm/` - Подтверждение сброса пароля

### Объявления

- `GET /ads/` - Список объявлений (с пагинацией и поиском)
- `POST /ads/` - Создание объявления (требуется авторизация)
- `GET /ads/{id}/` - Детальная информация об объявлении
- `PATCH /ads/{id}/` - Обновление объявления (только свое или админ)
- `DELETE /ads/{id}/` - Удаление объявления (только свое или админ)
- `GET /ads/{id}/comments/` - Список комментариев к объявлению
- `POST /ads/{id}/comments/` - Создание комментария (требуется авторизация)

### Комментарии

- `GET /ads/comments/` - Список всех комментариев
- `GET /ads/comments/{id}/` - Детальная информация о комментарии
- `PATCH /ads/comments/{id}/` - Обновление комментария (только свой или админ)
- `DELETE /ads/comments/{id}/` - Удаление комментария (только свой или админ)

### Документация API

- `GET /swagger/` - Swagger UI документация
- `GET /redoc/` - ReDoc документация

## Поиск и фильтрация

- Поиск по названию: `GET /ads/?search=название`
- Сортировка: `GET /ads/?ordering=-created_at` (по дате) или `?ordering=price` (по цене)

## Permissions

### Анонимный пользователь может:
- Просматривать список объявлений
- Просматривать детальную информацию об объявлении
- Просматривать комментарии

### Авторизованный пользователь может:
- Все права анонимного пользователя
- Создавать объявления
- Редактировать и удалять свои объявления
- Создавать комментарии
- Редактировать и удалять свои комментарии

### Администратор может:
- Все права обычного пользователя
- Редактировать и удалять любые объявления
- Редактировать и удалять любые комментарии

## Тестирование

Для запуска тестов используйте pytest:

```bash
pytest
```

С покрытием кода:

```bash
pytest --cov=users --cov=ads
```

## Структура проекта

```
ads_backend/
├── ads_project/          # Основные настройки проекта
│   ├── settings.py       # Настройки Django
│   ├── urls.py          # Главный URL конфиг
│   └── ...
├── users/                # Приложение пользователей
│   ├── models.py        # Модель User
│   ├── views.py         # Views для авторизации
│   ├── serializers.py   # Сериализаторы
│   ├── urls.py          # URL маршруты
│   └── tests.py         # Тесты
├── ads/                  # Приложение объявлений
│   ├── models.py        # Модели Ad и Comment
│   ├── views.py         # Views для объявлений
│   ├── serializers.py   # Сериализаторы
│   ├── permissions.py   # Кастомные permissions
│   ├── urls.py          # URL маршруты
│   └── tests.py         # Тесты
├── conftest.py          # Фикстуры для pytest
├── requirements.txt     # Зависимости
├── Dockerfile          # Docker образ
├── docker-compose.yml  # Docker Compose конфигурация
└── README.md          # Документация
```

## Переменные окружения

Для настройки можно использовать следующие переменные окружения:

- `POSTGRES_DB` - имя базы данных (по умолчанию: ads_db)
- `POSTGRES_USER` - пользователь БД (по умолчанию: postgres)
- `POSTGRES_PASSWORD` - пароль БД (по умолчанию: postgres)
- `POSTGRES_HOST` - хост БД (по умолчанию: localhost)
- `POSTGRES_PORT` - порт БД (по умолчанию: 5432)
- `EMAIL_HOST` - SMTP сервер для отправки email
- `EMAIL_PORT` - порт SMTP сервера
- `EMAIL_HOST_USER` - пользователь для SMTP
- `EMAIL_HOST_PASSWORD` - пароль для SMTP
- `DEFAULT_FROM_EMAIL` - email отправителя
- `PASSWORD_RESET_URL` - базовый URL для ссылки сброса пароля

## Примечания

- В режиме разработки email отправляется в консоль (EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend')
- Для продакшена необходимо настроить реальный SMTP сервер
- SECRET_KEY в settings.py должен быть изменен в продакшене
- CORS настроен для разрешения всех источников в разработке
