from aiogram import types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

# ================= КОНПКИ ======================
user_kb = [
    [types.KeyboardButton(text='🎫 Мои билеты')],
    [types.KeyboardButton(text='🎟️ Просмотр билетов')]
]
user_keyboard = types.ReplyKeyboardMarkup(
    keyboard=user_kb,
    resize_keyboard=True
)
# --------------------------------------------------------------
admin_kb = [
    [types.KeyboardButton(text='➕ Добавить поездку')],
    [types.KeyboardButton(text='❌ Выйти из админки')]
]
admin_keyboard = types.ReplyKeyboardMarkup(
    keyboard=admin_kb,
    resize_keyboard=True
)
# --------------------------------------------------------------


def get_buy_kb(trip_id: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.add(InlineKeyboardButton(
        text="Купить",
        callback_data=f"buy_{trip_id}"
    ))

    return builder.as_markup()
