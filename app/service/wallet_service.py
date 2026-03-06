from sqlalchemy import select

from app.database.session import AsyncSessionLocal
from app.service.user_service import UserService
from app.repository.wallet_repository import WalletRepository



class WalletService:
    @staticmethod
    async def get_wallet(tg_id: int):
        user = await UserService.get_user(tg_id=tg_id)

        async with AsyncSessionLocal() as session:
            user_wallet = await WalletRepository.get_user_wallet(
                session=session,
                user_id=user.id
            )
            return user_wallet









