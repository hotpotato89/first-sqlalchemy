from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.schemas import UserForm

from app.services.users_services import add_user_service, get_users_service, get_user_by_id_service

router = APIRouter(tags=['Users'])

@router.post('/users')
async def add_user(user_data: UserForm, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await add_user_service(db, user_data)
    if not result.success:
        if result.error_code == 'conflict':
            raise HTTPException(status_code=409, detail=result.message)
        raise HTTPException(status_code=500, detail=result.message)
    return result

@router.get('/users')
async def get_users(db: Annotated[AsyncSession, Depends(get_db)]):
    result = await get_users_service(db)
    if not result.success:
        if result.error_code == 'empty':
            raise HTTPException(status_code=404, detail=result.message)
    return result

@router.get('/users/{id}')
async def get_user_by_id(db: Annotated[AsyncSession, Depends(get_db)], id: int):
    result = await get_user_by_id_service(db, id)
    if not result.success:
        if result.error_code == 'empty':
            raise HTTPException(status_code=404, detail=result.message)
    return result