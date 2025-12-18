import pytest
from rest_framework import status
from ads.models import Ad, Comment


@pytest.mark.django_db
class TestAdList:
    """Тесты для списка объявлений"""
    
    def test_get_ads_list_anonymous(self, api_client, ad):
        """Тест получения списка объявлений анонимным пользователем"""
        response = api_client.get('/ads/')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
    
    def test_get_ads_list_authenticated(self, authenticated_client, ad):
        """Тест получения списка объявлений аутентифицированным пользователем"""
        response = authenticated_client.get('/ads/')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
    
    def test_create_ad_authenticated(self, authenticated_client, user):
        """Тест создания объявления аутентифицированным пользователем"""
        data = {
            'title': 'New Ad',
            'price': 2000,
            'description': 'New description'
        }
        response = authenticated_client.post('/ads/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert Ad.objects.filter(title='New Ad').exists()
    
    def test_create_ad_anonymous(self, api_client):
        """Тест создания объявления анонимным пользователем"""
        data = {
            'title': 'New Ad',
            'price': 2000,
            'description': 'New description'
        }
        response = api_client.post('/ads/', data)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    def test_search_ads_by_title(self, api_client, ad, user):
        """Тест поиска объявлений по названию"""
        # Создаем еще одно объявление
        Ad.objects.create(
            title='Another Ad',
            price=1500,
            description='Another description',
            author=user
        )
        
        response = api_client.get('/ads/?search=Test')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
        assert response.data['results'][0]['title'] == 'Test Ad'


@pytest.mark.django_db
class TestAdDetail:
    """Тесты для детального просмотра объявления"""
    
    def test_get_ad_detail(self, api_client, ad):
        """Тест получения детальной информации об объявлении"""
        response = api_client.get(f'/ads/{ad.id}/')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['title'] == ad.title
    
    def test_update_own_ad(self, authenticated_client, user, ad):
        """Тест обновления своего объявления"""
        data = {'title': 'Updated Title'}
        response = authenticated_client.patch(f'/ads/{ad.id}/', data)
        assert response.status_code == status.HTTP_200_OK
        ad.refresh_from_db()
        assert ad.title == 'Updated Title'
    
    def test_update_other_user_ad(self, authenticated_client, admin_user, ad):
        """Тест обновления чужого объявления обычным пользователем"""
        # Создаем объявление от другого пользователя
        other_ad = Ad.objects.create(
            title='Other Ad',
            price=1000,
            description='Other description',
            author=admin_user
        )
        
        data = {'title': 'Hacked Title'}
        response = authenticated_client.patch(f'/ads/{other_ad.id}/', data)
        assert response.status_code == status.HTTP_403_FORBIDDEN
    
    def test_admin_can_update_any_ad(self, admin_client, user, ad):
        """Тест обновления любого объявления администратором"""
        data = {'title': 'Admin Updated Title'}
        response = admin_client.patch(f'/ads/{ad.id}/', data)
        assert response.status_code == status.HTTP_200_OK
        ad.refresh_from_db()
        assert ad.title == 'Admin Updated Title'
    
    def test_delete_own_ad(self, authenticated_client, user, ad):
        """Тест удаления своего объявления"""
        response = authenticated_client.delete(f'/ads/{ad.id}/')
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Ad.objects.filter(id=ad.id).exists()
    
    def test_delete_other_user_ad(self, authenticated_client, admin_user):
        """Тест удаления чужого объявления обычным пользователем"""
        other_ad = Ad.objects.create(
            title='Other Ad',
            price=1000,
            description='Other description',
            author=admin_user
        )
        response = authenticated_client.delete(f'/ads/{other_ad.id}/')
        assert response.status_code == status.HTTP_403_FORBIDDEN
    
    def test_admin_can_delete_any_ad(self, admin_client, user, ad):
        """Тест удаления любого объявления администратором"""
        response = admin_client.delete(f'/ads/{ad.id}/')
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Ad.objects.filter(id=ad.id).exists()


@pytest.mark.django_db
class TestAdComments:
    """Тесты для комментариев к объявлениям"""
    
    def test_get_ad_comments(self, api_client, ad, comment):
        """Тест получения комментариев к объявлению"""
        response = api_client.get(f'/ads/{ad.id}/comments/')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == 1
    
    def test_create_comment_authenticated(self, authenticated_client, ad):
        """Тест создания комментария аутентифицированным пользователем"""
        data = {'text': 'New comment'}
        response = authenticated_client.post(f'/ads/{ad.id}/comments/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert Comment.objects.filter(text='New comment').exists()
    
    def test_create_comment_anonymous(self, api_client, ad):
        """Тест создания комментария анонимным пользователем"""
        data = {'text': 'New comment'}
        response = api_client.post(f'/ads/{ad.id}/comments/', data)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
class TestCommentCRUD:
    """Тесты для CRUD операций с комментариями"""
    
    def test_get_comment_list(self, api_client, comment):
        """Тест получения списка комментариев"""
        response = api_client.get('/ads/comments/')
        assert response.status_code == status.HTTP_200_OK
    
    def test_create_comment_via_endpoint(self, authenticated_client, ad):
        """Тест создания комментария через отдельный endpoint"""
        data = {
            'text': 'New comment via endpoint',
            'ad': ad.id
        }
        response = authenticated_client.post('/ads/comments/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert Comment.objects.filter(text='New comment via endpoint').exists()
    
    def test_get_comment_detail(self, api_client, comment):
        """Тест получения детальной информации о комментарии"""
        response = api_client.get(f'/ads/comments/{comment.id}/')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['text'] == comment.text
    
    def test_update_own_comment(self, authenticated_client, user, ad, comment):
        """Тест обновления своего комментария"""
        data = {'text': 'Updated comment'}
        response = authenticated_client.patch(f'/ads/comments/{comment.id}/', data)
        assert response.status_code == status.HTTP_200_OK
        comment.refresh_from_db()
        assert comment.text == 'Updated comment'
    
    def test_update_other_user_comment(self, authenticated_client, admin_user, ad):
        """Тест обновления чужого комментария"""
        other_comment = Comment.objects.create(
            text='Other comment',
            author=admin_user,
            ad=ad
        )
        data = {'text': 'Hacked comment'}
        response = authenticated_client.patch(f'/ads/comments/{other_comment.id}/', data)
        assert response.status_code == status.HTTP_403_FORBIDDEN
    
    def test_admin_can_update_any_comment(self, admin_client, user, ad, comment):
        """Тест обновления любого комментария администратором"""
        data = {'text': 'Admin updated comment'}
        response = admin_client.patch(f'/ads/comments/{comment.id}/', data)
        assert response.status_code == status.HTTP_200_OK
        comment.refresh_from_db()
        assert comment.text == 'Admin updated comment'
    
    def test_delete_own_comment(self, authenticated_client, user, ad, comment):
        """Тест удаления своего комментария"""
        response = authenticated_client.delete(f'/ads/comments/{comment.id}/')
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Comment.objects.filter(id=comment.id).exists()
    
    def test_admin_can_delete_any_comment(self, admin_client, user, ad, comment):
        """Тест удаления любого комментария администратором"""
        response = admin_client.delete(f'/ads/comments/{comment.id}/')
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Comment.objects.filter(id=comment.id).exists()


@pytest.mark.django_db
class TestPagination:
    """Тесты для пагинации"""
    
    def test_ads_pagination(self, api_client, user):
        """Тест пагинации объявлений (максимум 4 на странице)"""
        # Создаем 6 объявлений
        for i in range(6):
            Ad.objects.create(
                title=f'Ad {i}',
                price=1000 + i,
                description=f'Description {i}',
                author=user
            )
        
        response = api_client.get('/ads/')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 4
        assert 'next' in response.data
        assert response.data['next'] is not None
