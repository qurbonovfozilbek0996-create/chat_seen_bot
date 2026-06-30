from aiogram import Router, F
from aiogram.types import Message

from config import ADMINS
from keyboards.reply.main_menu import main_menu

router = Router()


@router.message(F.text == "🔙 Asosiy menyu")
async def back_to_main_menu(message: Message):
    is_admin = message.from_user.id in ADMINS

    await message.answer(
        "🏠 Asosiy menyuga qaytdingiz.",
        reply_markup=main_menu(is_admin)
    )
