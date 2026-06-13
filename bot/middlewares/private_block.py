from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message

GAME_COMMANDS = [
    "лаб", "заразить", "магазин", "купить", "продать", "инвентарь",
    "исследования", "исследовать", "мутация", "вирусы",
    "альянс", "рейд", "атаковать", "ежедневка", "достижения",
    "задания", "топ", "рынок", "лечиться", "вакцина", "аптечка",
    "профиль", "admin",
]


class PrivateBlockMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any]
    ) -> Any:
        if event.chat.type == "private":
            text = event.text or ""
            if text.startswith("!"):
                cmd = text.split()[0][1:].lower() if text.split() else ""
                if any(cmd.startswith(gc) for gc in GAME_COMMANDS):
                    await event.answer(
                        "🎮 BioWars — это групповая игра!\n\n"
                        "Добавьте бота в группу, чтобы играть с друзьями.\n\n"
                        "👉 Пригласите бота в чат и используйте команды там!"
                    )
                    return None
            if text.startswith("/start") or text.startswith("/help"):
                await event.answer(
                    "🎮 **Добро пожаловать в BioWars!**\n\n"
                    "Это групповая MMORPG-стратегия.\n\n"
                    "📌 **Как играть:**\n"
                    "1. Добавьте бота в группу\n"
                    "2. Используйте команды с префиксом `!`\n"
                    "3. Сражайтесь с друзьями!\n\n"
                    "👉 Добавьте меня в группу и начните игру!"
                )
                return None
        return await handler(event, data)
