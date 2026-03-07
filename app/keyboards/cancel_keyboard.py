from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def cancel_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🙅‍♂️ Cancel",
                callback_data="cancel_operation",
                style="danger"
            )
        ]
    ])