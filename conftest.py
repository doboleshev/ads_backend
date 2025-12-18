import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from ads.models import Ad, Comment

User = get_user_model()


@pytest.fixture
def api_client():
    """Фикстура для API клиента"""
    return APIClient()


@pytest.fixture
def user():
    """Фикстура для создания обычного пользователя"""
    return User.objects.create_user(
        email='user@test.com',
        password='testpass123',
        first_name='Test',
        last_name='User',
        phone='+1234567890',
        role='user'
    )


@pytest.fixture
def admin_user():
    """Фикстура для создания администратора"""
    return User.objects.create_user(
        email='admin@test.com',
        password='testpass123',
        first_name='Admin',
        last_name='User',
        phone='+1234567891',
        role='admin'
    )


@pytest.fixture
def authenticated_client(api_client, user):
    """Фикстура для аутентифицированного клиента"""
    api_client.force_authenticate(user=user)
    return api_client


@pytest.fixture
def admin_client(api_client, admin_user):
    """Фикстура для аутентифицированного админа"""
    api_client.force_authenticate(user=admin_user)
    return api_client


@pytest.fixture
def ad(user):
    """Фикстура для создания объявления"""
    return Ad.objects.create(
        title='Test Ad',
        price=1000,
        description='Test description',
        author=user
    )


@pytest.fixture
def comment(user, ad):
    """Фикстура для создания комментария"""
    return Comment.objects.create(
        text='Test comment',
        author=user,
        ad=ad
    )
