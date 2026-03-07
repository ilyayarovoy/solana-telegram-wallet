from sqlalchemy import Integer, String, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

from app.database.models.wallets import Wallet

class User(Base):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id: Mapped[int] = mapped_column(Integer, nullable=False)
    username: Mapped[str] = mapped_column(String, nullable=False)
    first_name: Mapped[str] = mapped_column(nullable=True)
    last_name: Mapped[str] = mapped_column(nullable=True)
    active_wallet: Mapped[str] = mapped_column(String(44), nullable=True)

    wallets: Mapped[list["Wallet"]] = relationship("Wallet", back_populates="user", cascade="all, delete-orphan")
