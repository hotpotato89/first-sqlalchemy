from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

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