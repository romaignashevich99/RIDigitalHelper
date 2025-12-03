import asyncio

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode

from app.config import load_config
from app.handlers import start as start_handlers
from app.handlers import user_site as user_site_handlers
from app.handlers import bot_order as bot_order_handlers
from app.handlers import site_audit as site_audit_handlers
from app.handlers import portfolio as portfolio_handlers
async def main():
    config = load_config()

    if not config.bot.token:
        raise RuntimeError("BOT_TOKEN не задан в .env")

    bot = Bot(token=config.bot.token, parse_mode=ParseMode.HTML)
    from aiogram.fsm.storage.memory import MemoryStorage

    dp = Dispatcher(storage=MemoryStorage())


    dp.include_router(start_handlers.router)
    dp.include_router(user_site_handlers.router)
    dp.include_router(bot_order_handlers.router)
    dp.include_router(site_audit_handlers.router)
    dp.include_router(portfolio_handlers.router)

    print("R&I Digital Helper запущен. Нажми Ctrl+C для остановки.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
