import time
from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message
from bot.utils.constants import COMMAND_COOLDOWN


class AntiSpamMiddleware(BaseMiddleware):
    def __init__(self):
        self.last_commands: Dict[int, float] = {}

    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any]
    ) -> Any:
        if not event.text or not event.text.startswith("!"):
            return await handler(event, data)

        user_id = event.from_user.id
        now = time.time()
        last = self.last_commands.get(user_id, 0)

        if now - last < COMMAND_COOLDOWN:
            await event.answer("⏳ Подождите перед следующей командой!")
            return None

        self.last_commands[user_id] = now
        return await handler(event, data)
