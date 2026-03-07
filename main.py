import asyncio
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from app.routers import start_router, my_wallets_router, add_wallet_router

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

async def main():

    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    # Роутеры--------------------------------
    dp.include_router(start_router.router)
    dp.include_router(add_wallet_router.router)
    dp.include_router(my_wallets_router.router)
    # Роутеры--------------------------------

    await dp.start_polling(bot)



if __name__ == '__main__':
    asyncio.run(main())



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
# asyncio.run(on_start_up_db())