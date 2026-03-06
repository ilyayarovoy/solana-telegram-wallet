from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def start_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🆕 Create Wallet",
                callback_data="start:create_wallet"
            )
        ],
        [
            InlineKeyboardButton(
                text="📥 Import Wallet",
                callback_data="start:import_wallet"
            )
        ]
    ])