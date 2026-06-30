from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def services_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⭐ Telegram Premium",
                    callback_data="service_premium"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⭐ Telegram Stars",
                    callback_data="service_stars"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🎁 Telegram Gifts",
                    callback_data="service_gifts"
                )
            ],
            [
                InlineKeyboardButton(
                    text="👁 Chat Seen",
                    callback_data="service_seen"
                )
            ],
            [
                InlineKeyboardButton(
                    text="❌ Yopish",
                    callback_data="close_services"
                )
            ]
        ]
    )
