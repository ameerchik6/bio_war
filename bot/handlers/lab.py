from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from bot.services.user_service import UserService
from bot.services.lab_service import LabService
from bot.repositories.lab_repo import LaboratoryRepository
from bot.repositories.infection_repo import InfectionRepository
from bot.utils.keyboards import lab_keyboard
from bot.utils.formatters import format_lab_info

router = Router()


@router.message(F.text.startswith("!лаб"))
async def cmd_lab(message: Message, session):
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
    disease_reduction = disease.production_reduction if disease else 0

    text = format_lab_info(user, lab, disease_reduction, disease)
    await message.answer(text, reply_markup=lab_keyboard(message.from_user.id))


@router.callback_query(F.data.startswith("lab_upgrade:"))
async def cb_lab_upgrade(callback: CallbackQuery, session):
    user_id = int(callback.data.split(":")[1])
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    lab_service = LabService(session)
    success, msg = await lab_service.upgrade_lab(user)
    await callback.answer(msg, show_alert=True)
    if success:
        lab_repo = LaboratoryRepository(session)
        lab = await lab_repo.get_or_create(user.id)
        inf_repo = InfectionRepository(session)
        disease = await inf_repo.get_active_disease(user.id)
        disease_reduction = disease.production_reduction if disease else 0
        await callback.message.edit_text(
            format_lab_info(user, lab, disease_reduction, disease),
            reply_markup=lab_keyboard(user_id)
        )


@router.callback_query(F.data.startswith("attack_upgrade:"))
async def cb_attack_upgrade(callback: CallbackQuery, session):
    user_id = int(callback.data.split(":")[1])
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    lab_service = LabService(session)
    success, msg = await lab_service.upgrade_attack(user)
    await callback.answer(msg, show_alert=True)


@router.callback_query(F.data.startswith("defense_upgrade:"))
async def cb_defense_upgrade(callback: CallbackQuery, session):
    user_id = int(callback.data.split(":")[1])
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    lab_service = LabService(session)
    success, msg = await lab_service.upgrade_defense(user)
    await callback.answer(msg, show_alert=True)
