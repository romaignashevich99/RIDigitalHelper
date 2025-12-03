from aiogram import Router, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

router = Router()

PORTFOLIO_URL = "https://www.ri-digital.org"  # если надо другой сайт — поменяем здесь


@router.message(F.text == "📂 Примеры работ")
async def show_portfolio(message: Message):
    text = (
        "Я собрал примеры своих работ на отдельном сайте 🖥\n\n"
        "Нажми кнопку ниже, чтобы посмотреть портфолио:"
    )

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Открыть сайт с примерами работ",
                    url=PORTFOLIO_URL,
                )
            ]
        ]
    )

    await message.answer(text, reply_markup=keyboard)
