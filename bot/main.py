import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties

from bot.config import settings
from bot.handlers import setup_handlers
from bot.middlewares.db_session import DBSessionMiddleware
from bot.middlewares.anti_spam import AntiSpamMiddleware
from bot.middlewares.private_block import PrivateBlockMiddleware
from bot.middlewares.error_handler import ErrorHandlerMiddleware
from bot.scheduler.setup import setup_scheduler
from bot.db.base import Base
from bot.db.engine import engine
from bot.seed import seed_data
from sqlalchemy import text


async def on_startup():
    async with engine.begin() as conn:
        await conn.execute(text('DROP SCHEMA public CASCADE'))
        await conn.execute(text('CREATE SCHEMA public'))
        await conn.run_sync(Base.metadata.create_all)
    await seed_data()


async def main():
    logging.basicConfig(
        level=getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO),
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    bot = Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode="Markdown"),
    )
    dp = Dispatcher()

    dp.message.middleware(ErrorHandlerMiddleware())
    dp.callback_query.middleware(ErrorHandlerMiddleware())
    dp.message.middleware(DBSessionMiddleware())
    dp.message.middleware(AntiSpamMiddleware())
    dp.message.middleware(PrivateBlockMiddleware())
    dp.callback_query.middleware(DBSessionMiddleware())

    setup_handlers(dp)

    scheduler = setup_scheduler()
    scheduler.start()

    await on_startup()

    logging.info("BioWars bot started!")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        scheduler.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
