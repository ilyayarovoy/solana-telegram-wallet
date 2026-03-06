from db.base import Base
from db.session import engine



#ВАЖНО ИМПОРТИРОВАТЬ МОДЕЛИ
# ЧТОБЫ Base.metadata.create_all(engine) понял, что их нужно импортировать
from db.models import users
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def drop_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)