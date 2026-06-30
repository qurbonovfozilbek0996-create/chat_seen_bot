from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from keyboards.inline.services import services_menu

router = Router()


@router.message(F.text == "📦 Xizmatlar")
async def services_handler(message: Message):
    await message.answer(
        "📦 <b>Xizmatlar</b>\n\n"
        "Quyidagi xizmatlardan birini tanlang:",
        reply_markup=services_menu()
    )


@router.callback_query(F.data == "service_premium")
async def premium_service(callback: CallbackQuery):
    await callback.message.edit_text(
        "👑 <b>Telegram Premium</b>\n\n"
        "💰 Narx: Tez orada qo'shiladi."
    )
    await callback.answer()


@router.callback_query(F.data == "service_stars")
async def stars_service(callback: CallbackQuery):
    await callback.message.edit_text(
        "⭐ <b>Telegram Stars</b>\n\n"
        "💰 Narx: Tez orada qo'shiladi."
    )
    await callback.answer()


@router.callback_query(F.data == "service_gifts")
async def gifts_service(callback: CallbackQuery):
    await callback.message.edit_text(
        "🎁 <b>Telegram Gifts</b>\n\n"
        "💰 Narx: Tez orada qo'shiladi."
    )
    await callback.answer()


@router.callback_query(F.data == "service_seen")
async def seen_service(callback: CallbackQuery):
    await callback.message.edit_text(
        "👁 <b>Chat Seen</b>\n\n"
        "💰 Narx: Tez orada qo'shiladi."
    )
    await callback.answer()


@router.callback_query(F.data == "close_services")
async def close_services(callback: CallbackQuery):
    await callback.message.delete()
    await callback.answer("Yopildi ✅")
