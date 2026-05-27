from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from app.models import User
from app.schemas import UserForm

from app.schemas import ReturnForm

async def add_user_service(db: AsyncSession, data: UserForm) -> ReturnForm:
    new_user = User(
        name=data.name,
        age=data.age,
        email=data.email,
    )
    db.add(new_user)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        return ReturnForm(
            success=False,
            message='Пользователь с таким email уже существует',
            error_code='conflict',
        )
    await db.refresh(new_user)
    return ReturnForm(
    success=True,
    message='Пользователь успешно добавлен',
    data={
        "id": new_user.id,
        "name": new_user.name,
        "age": new_user.age,
        "email": new_user.email,
        "reg_date": new_user.reg_date.isoformat() if new_user.reg_date else None
    },
    )

async def get_users_service(db: AsyncSession) -> ReturnForm:
    result = await db.execute(select(User))
    users = result.scalars().all()

    if not users:
        return ReturnForm(
            success=False,
            message='База данных пуста',
            error_code='empty',
        )

    data = [
        {
            'id': user.id,
            'name': user.name,
            'age': user.age,
            'email': user.email,
            "reg_date": user.reg_date.isoformat() if user.reg_date else None
        }
        for user in users
    ]
    return ReturnForm(
        success=True,
        message=f'Получено {len(users)} пользователей',
        data=data,
    )

async def get_user_by_id_service(db: AsyncSession, id: int) -> ReturnForm:
    result = await db.execute(select(User).where(User.id == id))
    user = result.scalar_one_or_none()
    if not user:
        return ReturnForm(
            success=False,
            message='Нет пользователя по такому айди',
            error_code='empty'
        )
    
    user = {
            'id': user.id,
            'name': user.name,
            'age': user.age,
            'email': user.email,
            "reg_date": user.reg_date.isoformat() if user.reg_date else None
        }

    return ReturnForm(
        success=True,
        message=f'Пользователь по айди {id} получен',
        data=user,
        id=user['id']
    )