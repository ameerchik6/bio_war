from aiogram import Router, F
from aiogram.types import Message
from bot.services.user_service import UserService
from bot.services.daily_service import DailyService

router = Router()


@router.message(F.text.startswith("!ежедневка"))
async def cmd_daily(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.from_user.username, message.from_user.first_name
    )
    daily_service = DailyService(session)
    success, msg = await daily_service.claim_daily(user)
    await message.answer(msg)
