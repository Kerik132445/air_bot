import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher

from config import TOKEN

from database.database import init_db

from handlers.user import user_router
from handlers.admin import admin_router

init_db()

bot = Bot(token=TOKEN)
dp = Dispatcher()
dp.include_routers(
    admin_router,
    user_router
)


async def main() -> None:
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
