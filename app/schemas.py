from pydantic import BaseModel, Field

from typing import Optional, Any

class ReturnForm(BaseModel):
    success: bool
    message: str
    id: Optional[int] = None
    data: Optional[Any] = None
    error_code: Optional[str] = None

class UserForm(BaseModel):
    name: str = Field(..., description='Имя пользователя')
    age: int = Field(..., ge=1, le=130, description='Возраст пользователя')
    email: str =  Field(..., description='Почта пользователя')