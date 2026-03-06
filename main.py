# import asyncio
# from app.database.init_db import init_db, drop_db
# from app.database.session import AsyncSessionLocal
# # from crud.users import create_user
#
# async def on_start_up_db():
#     await init_db()
#
# async def drop_database():
#     await drop_db()
#
# # async def create_user_test():
# #     async with AsyncSessionLocal() as session:
# #         user = await create_user(db=session, tg_id=123, username="Avarde808")
# #     print(f"{user.id}, {user.username} Создан")
#
#
#
# asyncio.run(on_start_up_db())



# import asyncio
#
# from aiogram import Bot, Dispatcher
# from app.routers import start_router, menu_router
#
# # УБРАТЬ ТОКЕН!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# TOKEN = '8332110138:AAEyFRFrm-7yoFutkpy54Cl6_LdaSLwRx2c'
# # УБРАТЬ ТОКЕН!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# async def main():
#
#     bot = Bot(token=TOKEN)
#     dp = Dispatcher()
#
#     # Роутеры--------------------------------
#     dp.include_router(start_router.router)
#     dp.include_router(menu_router.router)
#     # Роутеры--------------------------------
#
#     await dp.start_polling(bot)
#
#
#
# if __name__ == '__main__':
#     asyncio.run(main())

import asyncio
from app.service.user_service import UserService
from app.service.wallet_service import WalletService

tg_id = 943635122

async def main():
    await WalletService.get_wallet(tg_id=tg_id)

if __name__ == '__main__':
    asyncio.run(main())