from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

from app.keyboards.main_menu import get_main_menu
from app.utils.texts import WELCOME_TEXT

router = Router()

# ТВОЙ admin_id – используй тот же, что в user_site / bot_order
ADMIN_ID = 6532049470


class SiteAudit(StatesGroup):
    waiting_for_url = State()
    waiting_for_goal = State()
    waiting_for_contact = State()
    waiting_for_comment = State()


def get_back_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard=[
            [KeyboardButton(text="⬅️ В главное меню")],
        ],
    )


@router.message(F.text == "🔍 Аудит сайта")
async def start_audit(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Сделаем экспресс-аудит сайта 🔍\n\n"
        "Отправь, пожалуйста, ссылку на сайт, который нужно посмотреть:",
        reply_markup=get_back_keyboard(),
    )
    await state.set_state(SiteAudit.waiting_for_url)


@router.message(SiteAudit.waiting_for_url)
async def process_url(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu())
        return

    await state.update_data(url=message.text)

    await message.answer(
        "Понял 👍\n"
        "Теперь напиши, какая у тебя основная цель / проблема:\n"
        "— мало заявок\n"
        "— люди не понимают оффер\n"
        "— медленно грузится\n"
        "— что-то ещё?",
        reply_markup=get_back_keyboard(),
    )
    await state.set_state(SiteAudit.waiting_for_goal)


@router.message(SiteAudit.waiting_for_goal)
async def process_goal(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu())
        return

    await state.update_data(goal=message.text)

    await message.answer(
        "Оставь, пожалуйста, контакт для ответа (телефон, Telegram или Instagram):",
        reply_markup=get_back_keyboard(),
    )
    await state.set_state(SiteAudit.waiting_for_contact)


@router.message(SiteAudit.waiting_for_contact)
async def process_contact(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu())
        return

    await state.update_data(contact=message.text)

    await message.answer(
        "Если хочешь, добавь комментарий / пожелания (или напиши «нет»):",
        reply_markup=get_back_keyboard(),
    )
    await state.set_state(SiteAudit.waiting_for_comment)


@router.message(SiteAudit.waiting_for_comment)
async def process_comment(message: Message, state: FSMContext):
    if message.text == "⬅️ В главное меню":
        await state.clear()
        await message.answer(WELCOME_TEXT, reply_markup=get_main_menu())
        return

    await state.update_data(comment=message.text)
    data = await state.get_data()

    audit_text = (
        "🔍 <b>Новая заявка на аудит сайта</b>\n\n"
        f"🌐 <b>Сайт:</b> {data['url']}\n"
        f"🎯 <b>Цель / проблема:</b> {data['goal']}\n"
        f"📞 <b>Контакт:</b> {data['contact']}\n"
        f"💬 <b>Комментарий:</b> {data['comment']}\n"
        f"👤 Пользователь: {message.from_user.full_name} (@{message.from_user.username})"
    )

    await message.bot.send_message(ADMIN_ID, audit_text)

    await message.answer(
        "Спасибо! Я посмотрю сайт и подготовлю для тебя обратную связь в удобном формате 🙌",
        reply_markup=get_main_menu(),
    )

    await state.clear()
