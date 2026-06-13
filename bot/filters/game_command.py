from aiogram.filters import BaseFilter
from aiogram.types import Message


class GameCommandFilter(BaseFilter):
    def __init__(self, prefix: str = "!"):
        self.prefix = prefix

    async def __call__(self, message: Message) -> bool:
        if not message.text:
            return False
        return message.text.startswith(self.prefix)
