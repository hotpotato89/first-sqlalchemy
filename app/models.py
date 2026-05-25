from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from datetime import datetime, timezone

class Base(DeclarativeBase):
    pass

class User(Base):

    __tablename__ = 'Users'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    age: Mapped[int] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(unique=True, nullable=False)
    reg_date: Mapped[datetime] = mapped_column(
        default=lambda: datetime.now(timezone.utc)
    )