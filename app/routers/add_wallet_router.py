from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from app.keyboards.start_menu_keyboard import start_menu_keyboard


router = Router()


@router.message(Command("add_wallet"))
async def menu_handler(message: Message, state: FSMContext):
    text = f"""
    💼 <b>Ваш YarSol кошелек 💎</b>
    
👆 <b>Выбери</b>

🆕 <b>Create Wallet - создать новый кошелек</b>
📥 <b>Import Wallet - импортировать свой кошелек</b>
    """

    await message.answer(text, parse_mode="HTML", reply_markup=start_menu_keyboard())

