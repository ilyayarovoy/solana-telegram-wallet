from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from app.service.wallet_service import WalletService
from sol_operation.sol_test import SolanaService

router = Router()


@router.message(Command("menu"))
async def menu_handler(message: Message):
    tg_id = message.from_user.id
    wallet = await WalletService.get_wallet(tg_id=tg_id)
    sol_balance = await SolanaService.get_balance(wallet)

    text = f"""
    💼 <b>Ваш YarSol кошелек</b>
    
👛 <b>Адрес:</b>

<code>{wallet.public_key}</code>

💰 Баланс: {sol_balance} SOL
    """

    await message.answer(text, parse_mode="HTML")

