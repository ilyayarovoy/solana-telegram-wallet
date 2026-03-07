from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from app.keyboards.my_wallets_keyboard import my_wallets_keyboard
from app.keyboards.start_menu_keyboard import start_menu_keyboard
from app.keyboards.change_active_wallet_keyboard import change_wallet_keyboard
from app.service.wallet_service import WalletService
from app.states.withdraw_states import WithdrawState
from app.keyboards.cancel_keyboard import cancel_keyboard

router = Router()

def short_address(address: str) -> str:
    """Сокращаем адрес до формата: abcd...wxyz"""
    return f"{address[:4]}...{address[-4:]}"

@router.message(Command("my_wallets"))
async def my_wallets_handler(message: Message, state: FSMContext):
    tg_id = message.from_user.id
    loading_msg = await message.answer("Получаю данные...")

    wallets, active_wallet = await WalletService.get_all_wallets_and_sol_balance_and_active_wallet(tg_id=tg_id)
    if not wallets:
        await loading_msg.edit_text("У вас пока нет кошельков 😕", reply_markup=start_menu_keyboard())
        return

    text = "👛 <b>Ваши кошельки</b>\n\n"

    for i, wallet in enumerate(wallets, start=1):
        text += f"{i}. <code>{wallet['public_key']}</code> — {wallet['balance']} SOL\n"

    text += "\n\n✅ <b>Активный кошелек:</b>\n"
    text += f"<code>{active_wallet}</code>\n\n"

    text += ("\n💡 Для дальнейших действий с кошельками используйте меню ниже.\n\n")

    await loading_msg.edit_text(text, parse_mode="HTML", reply_markup=my_wallets_keyboard())


@router.callback_query(lambda query: query.data == 'my_wallets:balance')
async def get_balance(callback: CallbackQuery, state: FSMContext):
    tg_id = callback.from_user.id
    sol_balance, pubkey = await WalletService.get_balance_active_wallet(tg_id=tg_id)
    text = f"💰 <b>Balance: {sol_balance}</b>\n"
    text += "\n\n✅ <b>Активный кошелек:</b>\n"
    text += f"<code>{pubkey}</code>\n\n"
    await callback.answer()
    await callback.message.edit_text(text, parse_mode="HTML", reply_markup=my_wallets_keyboard())

@router.callback_query(lambda query: query.data == 'my_wallets:deposit')
async def deposit(callback: CallbackQuery):
    tg_id = callback.from_user.id
    active_pubkey = await WalletService.get_active_wallet_public_address(tg_id=tg_id)
    text = "📥 <b>Пополнение кошелька</b>\n\n"
    text += "Отправьте <b>SOL</b> на адрес ниже:\n\n"
    text += f"<code>{active_pubkey}</code>\n\n"
    text += "⚠️ Отправляйте только <b>SOL</b> или токены сети <b>Solana</b>\n"
    text += "После отправки средства появятся автоматически."
    await callback.message.edit_text(
        text,
        parse_mode="HTML",
        reply_markup=my_wallets_keyboard()
    )

    await callback.answer()

@router.callback_query(lambda query: query.data == 'my_wallets:withdraw')
async def withdraw(callback: CallbackQuery, state: FSMContext):
    text = (
        "📤 <b>Withdraw SOL</b>\n\n"
        "Введите адрес получателя:"
    )

    await callback.message.answer(text, parse_mode="HTML", reply_markup=cancel_keyboard())
    await state.set_state(WithdrawState.waiting_for_address)
    await callback.answer()

@router.message(WithdrawState.waiting_for_address)
async def withdraw_get_address(message: Message, state: FSMContext):
    address = message.text
    if len(address) != 44:
        await message.answer("❌ Неверный адрес. Попробуйте снова.")
        return
    await state.update_data(address=address)
    await message.answer(
        "💰 Введите сумму SOL для отправки:", reply_markup=cancel_keyboard()
    )
    await state.set_state(WithdrawState.waiting_for_amount)

@router.message(WithdrawState.waiting_for_amount)
async def withdraw_get_amount(message: Message, state: FSMContext):
    try:
        amount = float(message.text)
    except ValueError as error:
        await message.answer("❌ Введите корректное число.", reply_markup=cancel_keyboard())
        return

    data = await state.get_data()

    tg_id = message.from_user.id

    address = data["address"]

    try:
        status_msg = await message.answer("Отправляю SOL...")
        tx = await WalletService.withdraw_sol(
            tg_id=tg_id,
            withdraw_address=address,
            amount_sol=amount
        )
        text = "✅ Транзакция отпрaвлена\n\n"
        text += f"<code>{tx.value}</code>\n"
        await status_msg.edit_text(text, parse_mode="HTML", reply_markup=my_wallets_keyboard())
    except ValueError as error:
        await message.answer(f"Ошибка! {error}", reply_markup=cancel_keyboard())



@router.callback_query(lambda query: query.data == 'my_wallets:change_active_wallet')
async def change_active_wallet(callback: CallbackQuery):
    await callback.message.delete()
    tg_id = callback.from_user.id
    wallets = await WalletService.get_all_wallet(tg_id=tg_id)
    current_active_wallet_private = await WalletService.get_active_wallet(tg_id=tg_id)
    current_active_wallet_public = await WalletService.get_active_wallet_public_address(tg_id=tg_id)
    text = "Ваши кошельки\n"
    for i, wallet in enumerate(wallets, start=1):
        text += f"{i}. <code>{wallet.public_key}</code>\n"
    text += "\n\n✅ - Активный кошелек:\n"
    text += f" <code>{current_active_wallet_public}</code>"
    text += "\n\n🔄 Выбери кошелек, чтобы сделать его активным"
    await callback.message.answer(text, parse_mode="HTML", reply_markup=change_wallet_keyboard(wallets=wallets, current_active_wallet=current_active_wallet_private))
    await callback.answer()


# Обработка callback установки нового активного ключа
@router.callback_query(lambda query: query.data.startswith('set_active_wallet:'))
async def set_active_wallet(callback: CallbackQuery):
    tg_id = callback.from_user.id
    pubkey = callback.data.split(":")[1]
    await WalletService.update_new_active_wallet(tg_id=tg_id, pubkey=pubkey)

    text = "✅ <b>Активный кошелек изменен</b>"
    text += "\n\n✅ - Активный кошелек:\n"
    text += f" <code>{pubkey}</code>"
    await callback.message.edit_text(
        text,
        parse_mode="HTML",
        reply_markup=my_wallets_keyboard()
    )

    await callback.answer("Кошелек изменен")

