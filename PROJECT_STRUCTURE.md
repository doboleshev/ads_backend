# Структура проекта

## Основные компоненты

### Приложение `users`
- **models.py** - Кастомная модель пользователя с полями: first_name, last_name, phone, email, role, image
- **views.py** - Views для регистрации, авторизации, профиля и восстановления пароля
- **serializers.py** - Сериализаторы для всех операций с пользователями
- **urls.py** - Маршруты для пользователей
- **tests.py** - Тесты для функционала пользователей

### Приложение `ads`
- **models.py** - Модели Ad (объявления) и Comment (отзывы)
- **views.py** - ViewSets для объявлений и комментариев с CRUD операциями
- **serializers.py** - Сериализаторы для объявлений и комментариев
- **permissions.py** - Кастомные permissions (IsOwnerOrAdmin, IsCommentOwnerOrAdmin)
- **urls.py** - Маршруты для объявлений
- **tests.py** - Тесты для функционала объявлений

### Конфигурация проекта
- **ads_project/settings.py** - Настройки Django с Postgres, CORS, JWT, Swagger
- **ads_project/urls.py** - Главный URL конфиг
- **conftest.py** - Фикстуры для pytest
- **pytest.ini** - Конфигурация pytest

### Docker
- **Dockerfile** - Образ приложения
- **docker-compose.yml** - Конфигурация для запуска с PostgreSQL

## Ключевые особенности реализации

1. **Авторизация через JWT** - используется email вместо username
2. **Восстановление пароля** - через email с токенами Django
3. **Permissions** - гибкая система прав доступа для разных ролей
4. **Поиск** - через django-filter по названию объявлений
5. **Пагинация** - 4 объявления на страницу
6. **Тесты** - полное покрытие основного функционала

## Следующие шаги

1. Выполните миграции: `python manage.py makemigrations && python manage.py migrate`
2. Создайте суперпользователя: `python manage.py createsuperuser`
3. Запустите сервер: `python manage.py runserver`
4. Откройте Swagger: http://localhost:8000/swagger/
