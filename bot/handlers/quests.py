from aiogram import Router, F
from aiogram.types import Message
from bot.services.user_service import UserService
from bot.services.quest_service import QuestService

router = Router()


@router.message(F.text.startswith("!задания"))
async def cmd_quests(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
    )
    quest_service = QuestService(session)
    quests = await quest_service.get_daily_quests()
    user_quests = await quest_service.get_user_quests(user.id)

    text = "📋 **Ежедневные задания:**\n\n"
    for q in quests:
        uq = next((uq for uq in user_quests if uq.quest_id == q.id), None)
        progress = uq.progress if uq else 0
        status = "✅" if uq and uq.completed else "⏳"
        text += f"{status} {q.name}: {progress}/{q.target_value}\n"
    await message.answer(text)
