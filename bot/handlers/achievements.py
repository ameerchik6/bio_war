from aiogram import Router, F
from aiogram.types import Message
from bot.services.user_service import UserService
from bot.repositories.achievement_repo import AchievementRepository

router = Router()


@router.message(F.text.startswith("!достижения"))
async def cmd_achievements(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
    )
    ach_repo = AchievementRepository(session)
    achievements = await ach_repo.get_all_achievements()
    user_achievements = await ach_repo.get_user_achievements(user.id)
    unlocked_ids = {ua.achievement_id for ua in user_achievements}

    text = "🏆 **Достижения:**\n\n"
    for ach in achievements:
        status = "✅" if ach.id in unlocked_ids else "🔒"
        text += f"{status} {ach.name}\n"
    await message.answer(text)
