from aiogram import Router, F
from aiogram.types import Message
from bot.repositories.user_repo import UserRepository
from bot.repositories.alliance_repo import AllianceRepository
from bot.utils.formatters import format_top_users

router = Router()


@router.message(F.text.startswith("!топ"))
async def cmd_top(message: Message, session):
    text = message.text or ""
    if "альянсов" in text:
        alliance_repo = AllianceRepository(session)
        top = await alliance_repo.get_top_alliances(10)
        result = "🏴 **Топ альянсов:**\n\n"
        for i, a in enumerate(top, 1):
            result += f"{i}. {a.name} — {a.total_score} очков\n"
        await message.answer(result)
        return

    user_repo = UserRepository(session)
    top = await user_repo.get_top_users(10, "experience", message.chat.id)
    await message.answer(format_top_users(top))
