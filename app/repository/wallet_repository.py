from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models.users import User
from app.database.models.wallets import Wallet

from sqlalchemy import select

class WalletRepository:

    @staticmethod
    async def get_user_wallet(session: AsyncSession, user_id: int):
        result = await session.execute(select(Wallet).where(Wallet.user_id == user_id))
        user_wallet = result.scalar_one_or_none()
        return user_wallet