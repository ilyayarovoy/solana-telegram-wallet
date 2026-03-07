from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models.users import User
from app.database.models.wallets import Wallet

from sqlalchemy import select

class WalletRepository:

    @staticmethod
    async def add_wallet(
            session: AsyncSession,
            user_id: int,
            private_full_key: str,
            public_key: str
    ):
        new_wallet = Wallet(
            private_full_key=private_full_key,
            public_key=public_key,
            user_id=user_id
        )
        session.add(new_wallet)
        await session.commit()
        return new_wallet

    @staticmethod
    async def get_exists_wallet(session: AsyncSession, user_id: int, private_full_key: str):
        result = await session.execute(
            select(Wallet).where(
                Wallet.user_id == user_id,
                Wallet.private_full_key == private_full_key
            )
        )
        user_wallet = result.scalar_one_or_none()
        return user_wallet

    @staticmethod
    async def get_all_user_wallets(session: AsyncSession, user_id):
        result = await session.execute(
            select(Wallet).where(
                Wallet.user_id == user_id
            )
        )
        wallets = result.scalars().all()
        return wallets