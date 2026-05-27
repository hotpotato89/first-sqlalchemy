import pytest
import aiohttp

from typing import AsyncGenerator

@pytest.fixture(scope='session')
async def session() -> AsyncGenerator[aiohttp.ClientSession]:
    async with aiohttp.ClientSession() as session:
        yield session

@pytest.fixture()
def url() -> str:
    return 'http://localhost:8000'