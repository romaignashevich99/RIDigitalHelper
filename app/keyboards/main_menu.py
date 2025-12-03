from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_main_menu() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard=[
            [
                KeyboardButton(text="📄 Хочу сайт"),
                KeyboardButton(text="🤖 Хочу Telegram-бота"),
            ],
            [
                KeyboardButton(text="🔍 Аудит сайта"),
            ],
            [
                KeyboardButton(text="📂 Примеры работ"),
                KeyboardButton(text="💬 Связаться с разработчиком"),
            ],
        ],
    )
    return keyboard
