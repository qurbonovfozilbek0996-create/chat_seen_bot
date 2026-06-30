from aiogram import Router, F
from aiogram.types import Message
from sqlalchemy import select, func

from config import ADMINS
from database.database import SessionLocal
from database.models.user import User
from keyboards.reply.admin_menu import admin_menu

router = Router()


@router.message(F.text == "🛠 Admin panel")
async def admin_panel(message: Message):
    if message.from_user.id not in ADMINS:
        await message.answer("❌ Siz admin emassiz.")
        return

    async with SessionLocal() as session:
        users = await session.scalar(select(func.count(User.id)))
        premium = await session.scalar(
            select(func.count(User.id)).where(User.is_premium == True)
        )
        balance = await session.scalar(select(func.sum(User.balance)))

    text = (
        "🛠 <b>Admin panel</b>\n\n"
        f"👥 Foydalanuvchilar: <b>{users}</b>\n"
        f"👑 Premium: <b>{premium}</b>\n"
        f"💰 Jami balans: <b>{balance or 0}</b> so'm\n\n"
        "👇 Kerakli bo'limni tanlang."
    )

    await message.answer(
        text,
        reply_markup=admin_menu()
    )
