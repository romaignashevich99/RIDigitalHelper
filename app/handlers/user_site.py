from app.keyboards.main_menu import get_main_menu
from app.utils.texts import WELCOME_TEXT
from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

router = Router()


def get_site_niche_keyboard() -> ReplyKeyboardMarkup:
    """
    Клавиатура с выбором ниши бизнеса.
    Пока просто варианты, потом добавим логику обработки.
    """
    keyboard = ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard=[
            [
                KeyboardButton(text="💄 Красота / услуги"),
                KeyboardButton(text="🛠 Ремонт / мастера"),
            ],
            [
                KeyboardButton(text="🍽 Кафе / еда"),
                KeyboardButton(text="🛍 Магазин / товары"),
            ],
            [
                KeyboardButton(text="👤 Эксперт / блогер"),
                KeyboardButton(text="Другое"),
            ],
            [
                KeyboardButton(text="⬅️ В главное меню"),
            ],
        ],
    )
    return keyboard


@router.message(F.text == "📄 Хочу сайт")
async def handle_want_site(message: Message):
    """
    Обработчик нажатия на кнопку "📄 Хочу сайт".
    Задаём первый вопрос и показываем клавиатуру ниш.
    """
    text = (
        "Отлично! Давай подберём сайт под твой бизнес 👇\n\n"
        "Выбери, пожалуйста, нишу, которая больше всего подходит:"
    )
    await message.answer(
        text,
        reply_markup=get_site_niche_keyboard()
    )


# Машина состояний для сбора заявки
class SiteOrder(StatesGroup):
    waiting_for_name = State()
    waiting_for_contact = State()
    waiting_for_description = State()


# Обработка выбора ниши
@router.message(
    F.text.in_(
        [
            "💄 Красота / услуги",
            "🛠 Ремонт / мастера",
            "🍽 Кафе / еда",
            "🛍 Магазин / товары",
            "👤 Эксперт / блогер",
            "Другое",
        ]
    )
)
async def process_niche(message: Message, state: FSMContext):
    # сохраняем выбранную нишу
    await state.update_data(niche=message.text)

    # задаём следующий вопрос
    await message.answer("Как вас зовут? 🙂")
    await state.set_state(SiteOrder.waiting_for_name)


# Имя → Контакт
@router.message(SiteOrder.waiting_for_name)
async def process_name(message: Message, state: FSMContext):
    # обработка кнопки "В главное меню" на этом шаге
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(
            WELCOME_TEXT,
            reply_markup=get_main_menu()
        )
        return

    await state.update_data(name=message.text)
    await message.answer("Оставьте контакт (телефон, Telegram или Instagram):")
    await state.set_state(SiteOrder.waiting_for_contact)


# Контакт → Описание задачи
@router.message(SiteOrder.waiting_for_contact)
async def process_contact(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(
            WELCOME_TEXT,
            reply_markup=get_main_menu()
        )
        return

    await state.update_data(contact=message.text)
    await message.answer("Коротко расскажите, что нужно сделать: 🙂")
    await state.set_state(SiteOrder.waiting_for_description)


# Финальный шаг → Отправляем тебе заявку
@router.message(SiteOrder.waiting_for_description)
async def process_description(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(
            WELCOME_TEXT,
            reply_markup=get_main_menu()
        )
        return

    await state.update_data(description=message.text)

    data = await state.get_data()

    # Формируем заявку
    order_text = (
        "📄 <b>Новая заявка на сайт</b>\n\n"
        f"🔸 <b>Ниша:</b> {data['niche']}\n"
        f"🔸 <b>Имя:</b> {data['name']}\n"
        f"🔸 <b>Контакт:</b> {data['contact']}\n"
        f"🔸 <b>Описание:</b> {data['description']}"
    )

    # отправляем заявку тебе (admin_id уже твой)
    admin_id = 6532049470
    await message.bot.send_message(admin_id, order_text)

    # сообщение пользователю
    await message.answer("Спасибо! Я скоро свяжусь с вами ❤️")

    await state.clear()


@router.message(F.text == "⬅️ В главное меню")
async def back_to_main_menu(message: Message, state: FSMContext):
    # очищаем состояние диалога (чтобы старая заявка не мешала)
    await state.clear()

    # показываем привет и главное меню
    await message.answer(
        WELCOME_TEXT,
        reply_markup=get_main_menu()
    )

