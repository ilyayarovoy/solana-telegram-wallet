from app.database.base import Base
from app.database.session import engine


#НЕ ЗАБЫТЬ ИМПОРТИРОВАТЬ МОДЕЛИ из models
from app.database.models import users, wallets
# ЧТОБЫ Base.metadata.create_all(engine) понял, что их нужно импортировать


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def drop_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)