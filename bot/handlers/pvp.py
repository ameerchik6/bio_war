import re
from aiogram import Router, F
from aiogram.types import Message
from bot.services.user_service import UserService
from bot.services.pvp_service import PVPService

router = Router()


@router.message(F.text.startswith("!заразить"))
async def cmd_infect(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id,
        message.chat.id,
        message.from_user.username,
        message.from_user.first_name,
    )
    await user_service.collect_pathogens(user)

    text = message.text or ""
    parts = text.split()

    pathogens = 10
    for part in parts[1:]:
        if part.isdigit():
            pathogens = int(part)
            break

    target_id = None
    if message.reply_to_message:
        target_id = message.reply_to_message.from_user.id
    else:
        match = re.search(r'@(\w+)', text)
        if match:
            username = match.group(1)
            target_user = await user_service.get_user_by_username(username, message.chat.id)
            if target_user:
                target_id = target_user.telegram_id
        else:
            match = re.search(r'(\d{5,})', text)
            if match:
                target_id = int(match.group(1))

    if target_id is None:
        await message.answer(
            "Укажите цель: ответом на сообщение, @username или Telegram ID.\n"
            "Примеры:\n"
            "• !заразить 100 (ответом на сообщение)\n"
            "• !заразить @username 50"
        )
        return

    if target_id == message.from_user.id:
        await message.answer("Нельзя заражать себя!")
        return

    target = await user_service.get_user(target_id, message.chat.id)
    if not target:
        await message.answer("Цель не найдена! Она должна быть зарегистрирована.")
        return

    pvp_service = PVPService(session)
    result = await pvp_service.attack(user, target, pathogens)
    await message.answer(result["message"])
