from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from config import ADMINS
from keyboards.reply.main_menu import main_menu
from services.user_service import get_or_create_user

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    is_admin = message.from_user.id in ADMINS

    await get_or_create_user(
        telegram_id=message.from_user.id,
        full_name=message.from_user.full_name,
        username=message.from_user.username,
        is_admin=is_admin,
    )

    text = (
        f"👋 Assalomu alaykum, <b>{message.from_user.full_name}</b>!\n\n"
        "Chat Seen Bot ⚡️ ga xush kelibsiz.\n\n"
        "👇 Kerakli bo'limni tanlang."
    )

    await message.answer(
        text,
        reply_markup=main_menu(is_admin)
    )
