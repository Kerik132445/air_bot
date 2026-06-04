from keyboards.keyboards import user_keyboard, get_buy_kb

from aiogram import types
from aiogram import F, Router
from aiogram.filters import Command, or_f
from aiogram.types import CallbackQuery

from database.database import buying_bilet, get_actual_trips, get_user_tickets

user_router = Router()


@user_router.message(Command("start"))
async def cmd_start(message: types.Message) -> None:
    await message.answer('ЙО!', reply_markup=user_keyboard)


# ============= ХЭНДЛЕР ДЛЯ РЕЙСОВ ===================

@user_router.message(or_f(Command("view_flgs"), F.text == '🎟️ Просмотр билетов'))
async def vew_flights(message: types.Message) -> None:
    trips = get_actual_trips()

    if not trips:
        await message.answer('ℹ️ Сейчас нет актуальных рейсов')
        return

    for trip in trips:
        kb_inline = get_buy_kb(trip_id=trip[0])
        await message.answer(
            f"ℹ️ ID поездки: <code>{trip[0]}</code>\n"
            f"📍 <b>Город назначения:</b> {trip[1]}\n"
            f"🕒 Время отправления: <i>{trip[2]}</i>\n"
            f"💺 Свободные места: <i>{trip[3]}</i>",
            reply_markup=kb_inline, parse_mode="HTML"
        )


# ============= КУПИТЬ БИЛЕТЫ =======================

@user_router.callback_query(F.data.startswith('buy_'))
async def backend(callback: CallbackQuery):
    trip_id = int(callback.data.replace("buy_", ""))

    success = buying_bilet(trip_id, user_id=callback.from_user.id)

    if success:
        await callback.answer(text="🟢 Вы купили билет!")
    else:
        await callback.answer(text="🔴 Извините, мест больше нет", show_alert=True)


# ============ ХЭНДЛЕР ДЛЯ СПИСКА БИЛЕТОВ =============

@user_router.message(or_f(Command("my_tickets"), F.text == '🎫 Мои билеты'))
async def show_my_tickets(message: types.Message):
    tickets = get_user_tickets(message.from_user.id)

    if not tickets:
        await message.answer(text="ℹ️ У Вас пока нет купленных билетов")
        return

    for ticket in tickets:
        await message.answer(
            f"🎟️ ID билета: <code>{ticket[0]}</code>\n"
            f"💺 ID поездки: <code>{ticket[2]}</code>\n"
            f"📍 <b>город: {ticket[3]}</b>\n"
            f"🕒 время отправления: <i>{ticket[4]}</i>", parse_mode="HTML"
        )
