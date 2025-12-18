import pytest
from django.contrib.auth import get_user_model
from rest_framework import status
from django.contrib.auth.tokens import default_token_generator
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

User = get_user_model()


@pytest.mark.django_db
class TestUserRegistration:
    """Тесты для регистрации пользователя"""
    
    def test_user_registration_success(self, api_client):
        """Тест успешной регистрации пользователя"""
        data = {
            'email': 'newuser@test.com',
            'password': 'TestPass123!',
            'password_repeat': 'TestPass123!',
            'first_name': 'New',
            'last_name': 'User',
            'phone': '+1234567890'
        }
        response = api_client.post('/users/register/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert User.objects.filter(email='newuser@test.com').exists()
    
    def test_user_registration_password_mismatch(self, api_client):
        """Тест регистрации с несовпадающими паролями"""
        data = {
            'email': 'newuser@test.com',
            'password': 'TestPass123!',
            'password_repeat': 'DifferentPass123!',
            'first_name': 'New',
            'last_name': 'User',
            'phone': '+1234567890'
        }
        response = api_client.post('/users/register/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
    
    def test_user_registration_duplicate_email(self, api_client, user):
        """Тест регистрации с существующим email"""
        data = {
            'email': user.email,
            'password': 'TestPass123!',
            'password_repeat': 'TestPass123!',
            'first_name': 'New',
            'last_name': 'User',
            'phone': '+1234567890'
        }
        response = api_client.post('/users/register/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestUserLogin:
    """Тесты для авторизации пользователя"""
    
    def test_user_login_success(self, api_client, user):
        """Тест успешной авторизации"""
        data = {
            'email': user.email,
            'password': 'testpass123'
        }
        response = api_client.post('/users/login/', data)
        assert response.status_code == status.HTTP_200_OK
        assert 'access' in response.data
        assert 'refresh' in response.data
    
    def test_user_login_invalid_credentials(self, api_client, user):
        """Тест авторизации с неверными данными"""
        data = {
            'email': user.email,
            'password': 'wrongpassword'
        }
        response = api_client.post('/users/login/', data)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
class TestUserProfile:
    """Тесты для профиля пользователя"""
    
    def test_get_user_profile(self, authenticated_client, user):
        """Тест получения профиля пользователя"""
        response = authenticated_client.get('/users/me/')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['email'] == user.email
    
    def test_update_user_profile(self, authenticated_client, user):
        """Тест обновления профиля пользователя"""
        data = {
            'first_name': 'Updated',
            'phone': '+9876543210'
        }
        response = authenticated_client.patch('/users/me/', data)
        assert response.status_code == status.HTTP_200_OK
        user.refresh_from_db()
        assert user.first_name == 'Updated'
    
    def test_get_profile_unauthorized(self, api_client):
        """Тест получения профиля без авторизации"""
        response = api_client.get('/users/me/')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
class TestPasswordReset:
    """Тесты для восстановления пароля"""
    
    def test_password_reset_request(self, api_client, user):
        """Тест запроса на сброс пароля"""
        from django.core import mail
        data = {'email': user.email}
        response = api_client.post('/users/reset_password/', data)
        assert response.status_code == status.HTTP_200_OK
        assert len(mail.outbox) == 1
    
    def test_password_reset_invalid_email(self, api_client):
        """Тест запроса сброса пароля с несуществующим email"""
        data = {'email': 'nonexistent@test.com'}
        response = api_client.post('/users/reset_password/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
    
    def test_password_reset_confirm(self, api_client, user):
        """Тест подтверждения сброса пароля"""
        # Генерируем токен и uid
        token = default_token_generator.make_token(user)
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        
        data = {
            'uid': uid,
            'token': token,
            'new_password': 'NewPass123!'
        }
        response = api_client.post('/users/reset_password_confirm/', data)
        assert response.status_code == status.HTTP_200_OK
        
        # Проверяем, что пароль изменился
        user.refresh_from_db()
        assert user.check_password('NewPass123!')
    
    def test_password_reset_confirm_invalid_token(self, api_client, user):
        """Тест подтверждения сброса пароля с неверным токеном"""
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        data = {
            'uid': uid,
            'token': 'invalid_token',
            'new_password': 'NewPass123!'
        }
        response = api_client.post('/users/reset_password_confirm/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
