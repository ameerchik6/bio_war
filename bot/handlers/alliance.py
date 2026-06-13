from aiogram import Router, F
from aiogram.types import Message
from bot.services.user_service import UserService
from bot.services.alliance_service import AllianceService
from bot.repositories.alliance_repo import AllianceRepository
from bot.utils.formatters import format_alliance_info

router = Router()


@router.message(F.text.startswith("!альянс"))
async def cmd_alliance(message: Message, session):
    text = message.text or ""
    parts = text.split(maxsplit=2)

    if len(parts) < 2:
        await message.answer(
            "Команды альянса:\n"
            "!альянс создать <имя>\n"
            "!альянс вступить <имя>\n"
            "!альянс выйти\n"
            "!альянс информация\n"
            "!альянс топ"
        )
        return

    action = parts[1].lower()
    try:
        user_service = UserService(session)
        user = await user_service.get_or_create_user(
            message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
        )
        alliance_service = AllianceService(session)

        if action == "создать":
            if len(parts) < 3:
                await message.answer("Укажите имя альянса: !альянс создать <имя>")
                return
            success, msg = await alliance_service.create_alliance(user, parts[2])
            await message.answer(msg)

        elif action == "вступить":
            if len(parts) < 3:
                await message.answer("Укажите имя альянса: !альянс вступить <имя>")
                return
            success, msg = await alliance_service.join_alliance(user, parts[2])
            await message.answer(msg)

        elif action == "выйти":
            success, msg = await alliance_service.leave_alliance(user)
            await message.answer(msg)

        elif action == "информация":
            alliance, result = await alliance_service.get_alliance_info(user)
            if alliance:
                await message.answer(format_alliance_info(alliance, result))
            else:
                await message.answer(result)

        elif action == "топ":
            alliance_repo = AllianceRepository(session)
            top = await alliance_repo.get_top_alliances(10)
            result = "🏴 **Топ альянсов:**\n\n"
            for i, a in enumerate(top, 1):
                result += f"{i}. {a.name} — {a.total_score} очков\n"
            await message.answer(result)

        else:
            await message.answer(
                "Неизвестная команда. Доступно:\n"
                "!альянс создать <имя>\n"
                "!альянс вступить <имя>\n"
                "!альянс выйти\n"
                "!альянс информация\n"
                "!альянс топ"
            )
    except Exception as e:
        await message.answer("❌ Ошибка при выполнении команды. Попробуйте позже.")
