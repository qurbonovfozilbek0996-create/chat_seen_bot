from aiogram import Router, F
from aiogram.types import Message
from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User

router = Router()


@router.message(F.text == "💳 Mening hisobim")
async def profile_handler(message: Message):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == message.from_user.id)
        )
        user = result.scalar_one_or_none()

    if not user:
        await message.answer("❌ Foydalanuvchi topilmadi.")
        return

    premium = "✅ Faol" if user.is_premium else "❌ Faol emas"

    text = (
        "👤 <b>Mening hisobim</b>\n\n"
        f"🆔 ID: <code>{user.telegram_id}</code>\n"
        f"👤 Ism: {user.full_name}\n"
        f"💰 Balans: <b>{user.balance}</b> so'm\n"
        f"👑 Premium: {premium}\n"
        f"📅 Ro'yxatdan o'tgan: {user.created_at.strftime('%d.%m.%Y %H:%M')}"
    )

    await message.answer(text)
