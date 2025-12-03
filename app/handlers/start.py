from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from aiogram.fsm.context import FSMContext

from app.keyboards.main_menu import get_main_menu
from app.utils.texts import WELCOME_TEXT

# Твой Telegram ID и ссылки для связи
ADMIN_ID = 6532049470  # твой Telegram ID
TELEGRAM_URL = f"tg://user?id={ADMIN_ID}"
WHATSAPP_URL = "https://wa.me/79999810715"  # твой номер WhatsApp

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    """Старт /start — показываем привет и главное меню."""
    await message.answer(
        WELCOME_TEXT,
        reply_markup=get_main_menu()
    )


@router.message(F.text == "💬 Связаться с разработчиком")
async def contact_developer(message: Message):
    """Кнопка 'Связаться с разработчиком' — показываем способы связи."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💬 Написать в Telegram",
                    url=TELEGRAM_URL,
                )
            ],
            [
                InlineKeyboardButton(
                    text="📞 Написать в WhatsApp",
                    url=WHATSAPP_URL,
                )
            ],
        ]
    )

    await message.answer(
        "Выберите удобный способ связи 👇",
        reply_markup=keyboard,
    )


@router.message(F.text == "⬅️ В главное меню")
async def back_to_main_menu(message: Message, state: FSMContext):
    """Глобальная кнопка 'назад в меню' — работает откуда угодно."""
    await state.clear()

    await message.answer(
        WELCOME_TEXT,
        reply_markup=get_main_menu(),
    )
@router.message(F.text == "/admin")
async def identify_admin(message: Message):
    await message.bot.send_message(
        message.from_user.id,
        "🔔 Это ЛИЧНЫЙ чат с ботом! Теперь именно сюда будут приходить все заявки.\n\n"
        "Можешь закрепить этот чат, чтобы не потерять 😊"
    )
