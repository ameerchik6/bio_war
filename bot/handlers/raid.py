from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from bot.services.user_service import UserService
from bot.services.raid_service import RaidService
from bot.utils.keyboards import raid_keyboard
from bot.utils.formatters import format_raid_info

router = Router()


@router.message(F.text.startswith("!рейд"))
async def cmd_raid(message: Message, session):
    try:
        raid_service = RaidService(session)
        raid = await raid_service.get_or_create_raid()
        damages = await raid_service.raid_repo.get_raid_damage(raid.id)
        await message.answer(
            format_raid_info(raid, damages),
            reply_markup=raid_keyboard(message.from_user.id, raid.id)
        )
    except Exception as e:
        await message.answer("❌ Ошибка при загрузке рейда. Попробуйте позже.")


@router.callback_query(F.data.startswith("raid_attack:"))
async def cb_raid_attack(callback: CallbackQuery, session):
    parts = callback.data.split(":")
    try:
        user_id = int(parts[1])
        raid_id = int(parts[2])
    except (IndexError, ValueError):
        await callback.answer("Некорректные данные кнопки!", show_alert=True)
        return

    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    try:
        user_service = UserService(session)
        user = await user_service.get_or_create_user(
            callback.from_user.id, callback.message.chat.id, callback.from_user.username, callback.from_user.first_name
        )

        pathogens = min(user.pathogens, 100)
        if pathogens <= 0:
            await callback.answer("Нет патогенов!", show_alert=True)
            return

        raid_service = RaidService(session)
        raid = await raid_service.raid_repo.get_active_raid()
        if not raid or raid.id != raid_id:
            await callback.answer("Рейд уже завершён или не найден!", show_alert=True)
            return

        success, msg = await raid_service.attack_boss(user, raid_id, pathogens)

        if raid.current_hp <= 0:
            await callback.answer(msg, show_alert=True)
            await callback.message.edit_reply_markup(reply_markup=None)
            return

        await callback.answer(msg, show_alert=True)
        damages = await raid_service.raid_repo.get_raid_damage(raid_id)
        await callback.message.edit_text(
            format_raid_info(raid, damages),
            reply_markup=raid_keyboard(callback.from_user.id, raid_id)
        )
    except Exception as e:
        await callback.answer("❌ Ошибка при атаке. Попробуйте позже.", show_alert=True)
