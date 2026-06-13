from aiogram import Router, F
from aiogram.types import Message
from bot.services.user_service import UserService
from bot.services.research_service import ResearchService
from bot.utils.formatters import format_research_list

router = Router()


@router.message(F.text.startswith("!исследования"))
async def cmd_researches(message: Message, session):
    try:
        user_service = UserService(session)
        user = await user_service.get_or_create_user(
            message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
        )
        research_service = ResearchService(session)
        await research_service.check_completed(user.id)
        researches = await research_service.get_all_researches()
        user_researches = await research_service.get_user_researches(user.id)
        await message.answer(format_research_list(researches, user_researches))
    except Exception as e:
        await message.answer("❌ Ошибка при загрузке исследований. Попробуйте позже.")


@router.message(F.text.startswith("!исследовать"))
async def cmd_research(message: Message, session):
    text = message.text or ""
    parts = text.split()
    if len(parts) < 2:
        await message.answer("Укажите номер исследования: !исследовать <номер>")
        return
    try:
        research_id = int(parts[1])
    except ValueError:
        await message.answer("Укажите номер!")
        return

    try:
        user_service = UserService(session)
        user = await user_service.get_or_create_user(
            message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
        )
        research_service = ResearchService(session)
        success, msg = await research_service.start_research(user, research_id)
        await message.answer(msg)
    except Exception as e:
        await message.answer("❌ Ошибка при запуске исследования. Попробуйте позже.")
