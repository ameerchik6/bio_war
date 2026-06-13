import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties

from bot.config import settings
from bot.handlers import setup_handlers
from bot.middlewares.db_session import DBSessionMiddleware
from bot.middlewares.anti_spam import AntiSpamMiddleware
from bot.middlewares.private_block import PrivateBlockMiddleware
from bot.scheduler.setup import setup_scheduler
from bot.db.base import Base
from bot.db.engine import engine


async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    bot = Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode="Markdown"),
    )
    dp = Dispatcher()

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
