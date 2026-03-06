from sqlalchemy import select

from app.database.session import AsyncSessionLocal
from app.repository.user_repository import UserRepository

from sol_operation.sol_test import SolanaService

class UserService:

    @staticmethod
    async def create_user(
            user_tg_id: int,
            user_name: str,
            first_name: str,
            last_name: str,
    ):
        async with AsyncSessionLocal() as session:
            user = await UserRepository.get_user_by_tg_id(session=session, tg_id=user_tg_id)

        if user:
            return


        public_key,full_key = await SolanaService.generate_wallet()


        return await UserRepository.create_new_user(
            session=session,
            user_tg_id=user_tg_id,
            user_name=user_name,
            first_name=first_name,
            last_name=last_name,
            public_key=public_key,
            full_key=full_key
        )


    @staticmethod
    async def get_user(tg_id: int):
        async with AsyncSessionLocal() as session:
            return await UserRepository.get_user_by_tg_id(
                session=session,
                tg_id=tg_id
            )



