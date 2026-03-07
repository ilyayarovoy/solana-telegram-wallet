import time

from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from app.service.user_service import UserService
from app.keyboards.start_menu_keyboard import start_menu_keyboard
from app.service.wallet_service import WalletService
from app.states.privatekey_states import ImportWalletState
from app.keyboards.cancel_keyboard import cancel_keyboard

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

Добро пожаловать в YarSol wallet бота 💎
"""
    await message.answer(text, parse_mode="HTML", reply_markup=start_menu_keyboard())


@router.callback_query(lambda query: query.data == 'start:create_wallet')
async def create_wallet(callback: CallbackQuery):
    tg_id = callback.from_user.id
    await callback.message.edit_text("Создаю кошелек.....")
    new_wallet = await WalletService.generate_wallet(tg_id=tg_id)
    text = f"""💼 <b>Ваш Solana кошелек создан</b>

👛 <b>Адрес:</b>
<code>{new_wallet.public_key}</code>

💰 <b>Баланс:</b> 0.0 SOL

/add_wallet - Добавить, импортировать кошелек

/my_wallets - Основное меню (для работы с кошельками)
"""

    await callback.message.edit_text(text, parse_mode="HTML")


@router.callback_query(lambda query: query.data == 'start:import_wallet')
async def import_wallet(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Пришлите ваш приватный ключ 🔐", reply_markup=cancel_keyboard())
    await state.set_state(ImportWalletState.private_key)
    await callback.answer()

@router.message(ImportWalletState.private_key)
async def get_private_key_from_chat(message: Message, state: FSMContext):
    await message.answer("Добавляю новый кошелек...")
    await state.update_data(private_key=message.text)
    data = await state.get_data()
    private_key = data["private_key"]
    tg_id = message.from_user.id

    try:
        wallet, sol_balance = await WalletService.import_exists_wallet(
            tg_id=tg_id,
            user_private_key=private_key
        )
    except ValueError as error:

        await message.answer(f"⚠️ Ошибка: {str(error)}", reply_markup=cancel_keyboard())
    await state.clear()
    await message.answer(f"""
    ✅ <b>Кошелек добавлен</b>
    
👛 <b>Адрес:</b>
<code>{wallet.public_key}</code>
    
💰 <b>Баланс:</b> {sol_balance} SOL


/add_wallet - Добавить, импортировать кошелек

/my_wallets - Список всех кошельков
""", parse_mode="HTML")


@router.callback_query(lambda query: query.data == 'cancel_operation')
async def import_wallet(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text("Операция отменена")
    await callback.answer()
    await callback.message.answer(f"""
        ➕ <b>/add_wallet - Добавить, импортировать кошелек</b>

📄 <b>/my_wallets - Основное меню (для работы с кошельками)</b>
    
    """, parse_mode="HTML")





