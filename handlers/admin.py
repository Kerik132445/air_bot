from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message
from aiogram.filters import Command, or_f
from aiogram.types import ReplyKeyboardRemove

from database.database import add_trip_to_bd

from config import ADMIN_ID

from keyboards.keyboards import user_keyboard, admin_keyboard

admin_router = Router()


# ================= СОСТОЯНИЯ ==================

class AdminStates(StatesGroup):
    waiting_for_destination = State()  # ждем город
    waiting_for_seats = State()  # ждем кол-во мест
    waiting_for_time = State()  # ждем время


# =========== ХЭНДЛЕР ДЛЯ /add_trip ================

@admin_router.message(or_f(Command("add_trip"), F.text == "➕ Добавить поездку"))
async def add_tip_cmd(message: Message, state: FSMContext):
    if message.from_user.id != ADMIN_ID:
        await message.answer('⚠️ У тебя нет на это прав')
        return

    else:
        # переключение состояния на адрес
        await state.set_state(AdminStates.waiting_for_destination)
        await message.answer("🗺️ Введите адрес поездки:", reply_markup=ReplyKeyboardRemove())


# хэндлер для города
@admin_router.message(AdminStates.waiting_for_destination)
async def add_destination(message: Message, state: FSMContext):
    # запись города в 'destition'
    await state.update_data(destination=message.text)
    await message.answer("💺 Введите кол-во доступных мест:")
    # переключение состояния на места
    await state.set_state(AdminStates.waiting_for_seats)


@admin_router.message(AdminStates.waiting_for_seats)  # хэндлер для мест
async def add_seats(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Нужно ввести число, а не буквы")
        return

    await state.update_data(seats=message.text)  # запись мест в 'seats'
    await message.answer("📅 Введите время отправления:")
    # переключение состояния на время
    await state.set_state(AdminStates.waiting_for_time)


@admin_router.message(AdminStates.waiting_for_time)  # хэндлер для времени
async def add_time(message: Message, state: FSMContext):
    await state.update_data(time=message.text)  # запись времени в 'time'

    data = await state.get_data()
    await state.clear()

    destination = data['destination']
    seats = int(data['seats'])
    time = data['time']

    add_trip_to_bd(
        destination=destination,
        departure_time=time,
        total_seats=seats
    )

    await message.answer("✅ Поездка успешно добавлена в базу!", reply_markup=admin_keyboard)


# ================== АДМИН ПАНЕЛЬ ============================
@admin_router.message(Command("admin"))
async def admin_panel(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        await message.answer("⚠️ Команда не найдена")
        return

    await message.answer("<b>🔑 Панель администратора активирована</b>",
                         reply_markup=admin_keyboard, parse_mode='HTML')

# ========================= ВЫХОД ИЗ ПАНЕЛИ ================================


@admin_router.message(or_f(Command("leave"), F.text == "❌ Выйти из админки"))
async def leave_admin_panel(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        await message.answer("⚠️ Команда не найдена")
        return

    await message.answer("<b>❌ Вы вышли из Панели администратора</b>",
                         reply_markup=user_keyboard, parse_mode='HTML')
