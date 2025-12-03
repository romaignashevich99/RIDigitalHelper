from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

from app.keyboards.main_menu import get_main_menu
from app.utils.texts import WELCOME_TEXT

# Укажи свой реальный admin_id как в user_site.py
ADMIN_ID = 6532049470

router = Router()


# Машина состояний для заявки на Telegram-бот
class BotOrder(StatesGroup):
    waiting_for_type = State()
    waiting_for_features = State()
    waiting_for_name = State()
    waiting_for_contact = State()
    waiting_for_description = State()


# Клавиатуры
def get_bot_types():
    keyboard = ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard=[
            [KeyboardButton(text="📨 Заявочный бот")],
            [KeyboardButton(text="🛍 Микро-магазин в Telegram")],
            [KeyboardButton(text="⚙ Автоматизации и админка")],
            [KeyboardButton(text="🤖 Бот с ChatGPT-ИИ")],
            [KeyboardButton(text="⬅️ В главное меню")],
        ]
    )
    return keyboard


def get_features_keyboard():
    keyboard = ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard=[
            [KeyboardButton(text="📥 Приём заявок / лидов")],
            [KeyboardButton(text="📊 Личный кабинет / админка")],
            [KeyboardButton(text="💳 Приём оплат")],
            [KeyboardButton(text="🤖 Генерация ответов ИИ")],
            [KeyboardButton(text="⬅️ В главное меню")],
        ]
    )
    return keyboard


# Первый шаг — пользователь нажимает кнопку
@router.message(F.text == "🤖 Хочу Telegram-бота")
async def start_bot_order(message: Message, state: FSMContext):
    await state.clear()

    await message.answer(
        "Отлично! Давай подберём Telegram-бота под твой бизнес 🚀\n\n"
        "Выбери тип бота:",
        reply_markup=get_bot_types(),
    )

    await state.set_state(BotOrder.waiting_for_type)


# Тип бота → следующий шаг
@router.message(BotOrder.waiting_for_type)
async def select_bot_type(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu())
        return

    await state.update_data(bot_type=message.text)

    await message.answer(
        "Отлично! А теперь выбери нужный функционал 👇",
        reply_markup=get_features_keyboard()
    )
    await state.set_state(BotOrder.waiting_for_features)


# Функционал → имя
@router.message(BotOrder.waiting_for_features)
async def select_features(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu())
        return

    await state.update_data(features=message.text)

    await message.answer("Как вас зовут? 🙂")
    await state.set_state(BotOrder.waiting_for_name)


# Имя → контакт
@router.message(BotOrder.waiting_for_name)
async def get_name(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu())
        return

    await state.update_data(name=message.text)

    await message.answer("Оставьте контакт (телефон / Telegram @username / Instagram):")
    await state.set_state(BotOrder.waiting_for_contact)


# Контакт → описание
@router.message(BotOrder.waiting_for_contact)
async def get_contact(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu())
        return

    await state.update_data(contact=message.text)

    await message.answer("Коротко опишите, что нужно сделать 🙂")
    await state.set_state(BotOrder.waiting_for_description)


# Финал → отправить заявку админу
@router.message(BotOrder.waiting_for_description)
async def finish_bot_order(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu())
        return

    await state.update_data(description=message.text)
    data = await state.get_data()

    # Формируем заявку
    order_text = (
        "🤖 <b>Новая заявка на Telegram-бота</b>\n\n"
        f"🔸 <b>Тип бота:</b> {data['bot_type']}\n"
        f"🔸 <b>Функционал:</b> {data['features']}\n"
        f"🔸 <b>Имя:</b> {data['name']}\n"
        f"🔸 <b>Контакт:</b> {data['contact']}\n"
        f"🔸 <b>Описание:</b> {data['description']}\n"
    )

    # Отправляем тебе
    await message.bot.send_message(ADMIN_ID, order_text)

    # Сообщение пользователю
    await message.answer(
        "Спасибо! Я скоро свяжусь с вами ❤️",
        reply_markup=get_main_menu()
    )

    await state.clear()
