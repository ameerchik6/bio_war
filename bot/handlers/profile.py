from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from bot.services.user_service import UserService
from bot.repositories.lab_repo import LaboratoryRepository
from bot.repositories.infection_repo import InfectionRepository
from bot.utils.formatters import format_user_profile
from bot.utils.keyboards import profile_keyboard

router = Router()


@router.message(F.text.startswith("!профиль"))
async def cmd_profile(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id,
        message.chat.id,
        message.from_user.username,
        message.from_user.first_name,
    )
    await user_service.collect_pathogens(user)

    lab_repo = LaboratoryRepository(session)
    lab = await lab_repo.get_or_create(user.id)

    inf_repo = InfectionRepository(session)
    disease = await inf_repo.get_active_disease(user.id)

    text = format_user_profile(user, lab, disease)
    await message.answer(text, reply_markup=profile_keyboard(message.from_user.id))


@router.callback_query(F.data.startswith("profile_lab:"))
async def cb_profile_lab(callback: CallbackQuery, session):
    user_id = int(callback.data.split(":")[1])
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    await callback.message.delete()
    await callback.message.answer("🔬 Откройте лабораторию: !лаб")


@router.callback_query(F.data.startswith("profile_inventory:"))
async def cb_profile_inventory(callback: CallbackQuery, session):
    user_id = int(callback.data.split(":")[1])
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    await callback.message.delete()
    await callback.message.answer("📦 Откройте инвентарь: !инвентарь")


@router.callback_query(F.data.startswith("profile_shop:"))
async def cb_profile_shop(callback: CallbackQuery, session):
    user_id = int(callback.data.split(":")[1])
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    await callback.message.delete()
    await callback.message.answer("🛒 Откройте магазин: !магазин")
