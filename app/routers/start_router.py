from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from app.service.user_service import UserService
from app.keyboards.start_menu_keyboard import start_menu_keyboard

router = Router()


@router.message(Command("start"))
async def start_handler(message: Message):
    user = message.from_user

    await UserService.create_user(
        user_tg_id=user.id,
        user_name=user.username,
        first_name=user.first_name,
        last_name=user.last_name
    )

    text = f"""
👋 <b>Привет, {user.first_name}!</b>

Добро пожаловать в бота 🚀


"""

    await message.answer(text, parse_mode="HTML", reply_markup=start_menu_keyboard())
