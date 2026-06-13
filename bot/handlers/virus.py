from aiogram import Router, F
from aiogram.types import Message
from bot.services.user_service import UserService
from bot.services.virus_service import VirusService

router = Router()


@router.message(F.text.startswith("!мутация"))
async def cmd_mutation(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
    )
    virus_service = VirusService(session)
    success, msg = await virus_service.mutate_virus(user)
    await message.answer(msg)
