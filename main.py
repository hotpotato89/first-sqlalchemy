from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.users import router as users_router

from app.core.lifespan import lifespan

app = FastAPI(lifespan=lifespan)

app.include_router(health_router)
app.include_router(users_router)