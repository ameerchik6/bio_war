from aiogram import Router, F
from aiogram.types import Message
from sqlalchemy import select, func
from bot.config import settings
from bot.services.admin_service import AdminService
from bot.models.user import User
from bot.models.alliance import Alliance
from bot.models.infection import Infection

router = Router()


@router.message(F.text.startswith("!admin"))
async def cmd_admin(message: Message, session):
    if message.from_user.id not in settings.admin_ids:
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
        success, msg = await admin_service.give_money(message.from_user.id, target_id, amount, message.chat.id)
        await message.answer(msg)

    elif action == "ban" and len(parts) >= 3:
        try:
            target_id = int(parts[2])
        except ValueError:
            await message.answer("Неверный ID!")
            return
        success, msg = await admin_service.ban_user(message.from_user.id, target_id, message.chat.id)
        await message.answer(msg)

    elif action == "unban" and len(parts) >= 3:
        try:
            target_id = int(parts[2])
        except ValueError:
            await message.answer("Неверный ID!")
            return
        success, msg = await admin_service.unban_user(message.from_user.id, target_id, message.chat.id)
        await message.answer(msg)

    elif action == "stats":
        total_users = await session.scalar(select(func.count(User.id)))
        total_groups = await session.scalar(
            select(func.count(func.distinct(User.chat_id))).where(User.chat_id.isnot(None))
        )
        total_infections = await session.scalar(select(func.count(Infection.id)))
        total_alliances = await session.scalar(select(func.count(Alliance.id)))
        total_coins = await session.scalar(select(func.coalesce(func.sum(User.coins), 0)))

        await message.answer(
            f"📊 **Статистика бота:**\n\n"
            f"👥 Пользователей: **{total_users}**\n"
            f"💬 Групп: **{total_groups}**\n"
            f"🦠 Заражений: **{total_infections}**\n"
            f"🏴 Альянсов: **{total_alliances}**\n"
            f"💰 Всего монет в обращении: **{total_coins}**"
        )

    else:
        await message.answer(
            "Неизвестная команда. Доступные команды:\n"
            "!admin money <ID> <сумма>\n"
            "!admin ban <ID>\n"
            "!admin unban <ID>\n"
            "!admin stats"
        )
