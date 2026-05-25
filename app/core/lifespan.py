from contextlib import asynccontextmanager
from fastapi import FastAPI

from sqlalchemy import text

from app.core.database import  AsyncSessionLocal, engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.session_factory = AsyncSessionLocal

    #Проверка
    async with engine.begin() as conn:
        await conn.execute(text('SELECT 1'))

    yield

    await engine.dispose()