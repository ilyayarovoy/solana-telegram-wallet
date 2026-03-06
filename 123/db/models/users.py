from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from db.base import Base


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id: Mapped[int] = mapped_column(Integer(), nullable=False)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
