from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from bot.services.user_service import UserService
from bot.services.daily_service import DailyService
from bot.utils.keyboards import daily_keyboard

router = Router()


@router.message(F.text.startswith("!ежедневка"))
async def cmd_daily(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
    )
    daily_service = DailyService(session)
    success, msg = await daily_service.claim_daily(user)
    await message.answer(msg, reply_markup=daily_keyboard(message.from_user.id))


@router.callback_query(F.data.startswith("daily_claim:"))
async def cb_daily_claim(callback: CallbackQuery, session):
    user_id = int(callback.data.split(":")[1])
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    daily_service = DailyService(session)
    success, msg = await daily_service.claim_daily(user)
    await callback.answer(msg, show_alert=True)
    if success:
        await callback.message.edit_reply_markup(reply_markup=None)
