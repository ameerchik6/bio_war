from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from bot.services.user_service import UserService
from bot.services.raid_service import RaidService
from bot.utils.keyboards import raid_keyboard
from bot.utils.formatters import format_raid_info

router = Router()


@router.message(F.text.startswith("!рейд"))
async def cmd_raid(message: Message, session):
    raid_service = RaidService(session)
    raid = await raid_service.get_or_create_raid()
    damages = await raid_service.raid_repo.get_raid_damage(raid.id)
    await message.answer(
        format_raid_info(raid, damages),
        reply_markup=raid_keyboard(message.from_user.id, raid.id)
    )


@router.callback_query(F.data.startswith("raid_attack:"))
async def cb_raid_attack(callback: CallbackQuery, session):
    parts = callback.data.split(":")
    user_id = int(parts[1])
    raid_id = int(parts[2])

    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        callback.from_user.id, callback.from_user.username, callback.from_user.first_name
    )

    pathogens = min(user.pathogens, 100)
    if pathogens <= 0:
        await callback.answer("Нет патогенов!", show_alert=True)
        return

    raid_service = RaidService(session)
    success, msg = await raid_service.attack_boss(user, raid_id, pathogens)
    await callback.answer(msg, show_alert=True)
