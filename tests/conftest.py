import pytest
import aiohttp

from faker import Faker

from typing import AsyncGenerator

fake = Faker()

@pytest.fixture(scope='session')
async def session() -> AsyncGenerator[aiohttp.ClientSession]:
    async with aiohttp.ClientSession() as session:
        yield session

@pytest.fixture()
def url() -> str:
    return 'http://localhost:8000'

@pytest.fixture()
def fake_user():
    return {
        'name': fake.first_name,
        'age': fake.random_int(1, 120),
        'email': fake.email,
    }