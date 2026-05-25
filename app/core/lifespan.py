from contextlib import asynccontextmanager
from fastapi import FastAPI

from sqlalchemy import text

from app.core.database import  AsyncSessionLocal, engine

from app.models import Base

@asynccontextmanager
async def lifespan(app: FastAPI):

    #Инициализация таблицы
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    app.state.session_factory = AsyncSessionLocal

    yield

    await engine.dispose()