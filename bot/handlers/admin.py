from aiogram import Router, F
from aiogram.types import Message
from bot.config import settings
from bot.services.admin_service import AdminService

router = Router()


@router.message(F.text.startswith("!admin"))
async def cmd_admin(message: Message, session):
    if message.from_user.id not in settings.ADMIN_IDS:
        await message.answer("⛔ Нет доступа!")
        return

    text = message.text or ""
    parts = text.split()

    if len(parts) < 2:
        await message.answer(
            "Команды админа:\n"
            "!admin money <ID> <сумма>\n"
            "!admin ban <ID>\n"
            "!admin unban <ID>"
        )
        return

    action = parts[1].lower()
    admin_service = AdminService(session)

    if action == "money" and len(parts) >= 4:
        try:
            target_id = int(parts[2])
            amount = int(parts[3])
        except ValueError:
            await message.answer("Неверные параметры!")
            return
        success, msg = await admin_service.give_money(message.from_user.id, target_id, amount)
        await message.answer(msg)

    elif action == "ban" and len(parts) >= 3:
        try:
            target_id = int(parts[2])
        except ValueError:
            await message.answer("Неверный ID!")
            return
        success, msg = await admin_service.ban_user(message.from_user.id, target_id)
        await message.answer(msg)

    elif action == "unban" and len(parts) >= 3:
        try:
            target_id = int(parts[2])
        except ValueError:
            await message.answer("Неверный ID!")
            return
        success, msg = await admin_service.unban_user(message.from_user.id, target_id)
        await message.answer(msg)
