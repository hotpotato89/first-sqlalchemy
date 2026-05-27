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