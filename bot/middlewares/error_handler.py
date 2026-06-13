import logging
from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery, TelegramObject

logger = logging.getLogger(__name__)


class ErrorHandlerMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        try:
            return await handler(event, data)
        except Exception as e:
            logger.exception(f"Unhandled exception: {type(e).__name__}: {e}")

            if isinstance(event, Message):
                await event.answer("❌ Произошла внутренняя ошибка. Попробуйте позже.")
            elif isinstance(event, CallbackQuery):
                await event.answer("❌ Произошла внутренняя ошибка.", show_alert=True)

            return None
