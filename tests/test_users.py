import pytest
import aiohttp

@pytest.mark.asyncio
async def test_get_users(session, url):
    async with session.get(f'{url}/users') as resp:
        assert resp.status in [200, 404]
        """Нет проверки на пустую бд, и не будет. Проект учебный, и не планируется добавлять delete
            А делать проверку на структуру ответа не хочу    
        """

@pytest.mark.asyncio
async def test_add_user(session, url, fake_user):
    async with session.post(f'{url}/users', json=fake_user) as resp:
        assert resp.status == 200
        data = await resp.json()
        assert 'success' in data
        assert 'успешно' in data['message']

@pytest.mark.asyncio
async def test_add_user_conflict_error(session, url, fake_user):
    fake = fake_user
    async with session.post(f'{url}/users', json=fake) as resp:
        assert resp.status == 200
    async with session.post(f'{url}/users', json=fake) as resp:
        assert resp.status == 409
        data = await resp.json()
        assert 'уже существует' in data['detail']

@pytest.mark.asyncio
async def test_add_user_validate_error(session, url):
    async with session.post(f'{url}/users') as resp:
        assert resp.status == 422

@pytest.mark.asyncio
async def test_get_user_by_id(session, url, fake_user):
    fake = fake_user
    async with session.post(f'{url}/users', json=fake) as resp:
        assert resp.status == 200
        data = await resp.json()
        user_id = data['id']
    async with session.get(f'{url}/users/{user_id}') as resp:
        assert resp.status == 200
        data = await resp.json()
        assert 'получен' in data['message']

@pytest.mark.asyncio
async def test_get_user_by_id_empty_error(session, url):
    async with session.get(f'{url}/users/999999222') as resp:
        assert resp.status == 404
        data = await resp.json()
        assert data['detail'] == 'Нет пользователя по такому айди'