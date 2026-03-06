from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from db.models.users import User


async def create_user(db: AsyncSession, tg_id: int, username: str):
    user = User(tg_id=tg_id, username=username)
    db.add(user)
    await db.commit()
    return user