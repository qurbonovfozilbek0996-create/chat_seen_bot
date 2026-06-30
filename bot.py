import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import BOT_TOKEN
from handlers.user.start import router as start_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)

dp = Dispatcher()


async def main():
    from database.init_db import init_db

    await init_db()

    dp.include_router(start_router)

    logging.info("🗄 Database tayyor.")
    logging.info("🚀 Chat Seen Bot ishga tushdi...")

    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())
