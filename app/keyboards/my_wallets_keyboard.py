from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def my_wallets_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💰 Balance",
                    callback_data="my_wallets:balance"
                ),
                InlineKeyboardButton(
                    text="📥 Deposit",
                    callback_data="my_wallets:deposit"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📤 Withdraw",
                    callback_data="my_wallets:withdraw"
                ),
                InlineKeyboardButton(
                    text="🔄 Change Active Wallet",
                    callback_data="my_wallets:change_active_wallet"
                )
            ]
        ]
    )