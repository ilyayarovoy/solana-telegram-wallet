from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models.users import User
from app.database.models.wallets import Wallet

from sqlalchemy import select

class UserRepository:


    @staticmethod
    async def get_user_by_tg_id(session: AsyncSession, tg_id: int):
        result = await session.execute(select(User).where(User.tg_id == tg_id))
        user = result.scalar_one_or_none()
        return user


    @staticmethod
    async def create_new_user(
            session: AsyncSession,
            user_tg_id: int,
            user_name: str,
            first_name: str,
            last_name: str,
            public_key: str,
            full_key: str
    ):
        new_user = User(
            tg_id=user_tg_id,
            username=user_name,
            first_name=first_name,
            last_name=last_name
        )

        new_wallet = Wallet(
            private_full_key=full_key,
            public_key=public_key
        )

        new_user.wallets.append(new_wallet)

        session.add(new_user)
        await session.commit()
        return new_user