from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def change_wallet_keyboard(wallets, current_active_wallet):
    buttons = []

    for wallet in wallets:
        is_active = wallet.private_full_key == current_active_wallet

        text = f"{wallet.public_key[:4]}...{wallet.public_key[4:]}"
        if is_active:
            text = f"✅ {text}"
        buttons.append([
            InlineKeyboardButton(
                text=text,
                callback_data=f"set_active_wallet:{wallet.public_key}"
            )
        ])

    return InlineKeyboardMarkup(inline_keyboard=buttons)