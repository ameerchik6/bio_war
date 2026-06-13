from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from bot.services.user_service import UserService
from bot.repositories.infection_repo import InfectionRepository
from bot.repositories.inventory_repo import InventoryRepository
from bot.utils.keyboards import treatment_keyboard

router = Router()


@router.message(F.text.startswith("!лечиться"))
async def cmd_treat(message: Message, session):
    inf_repo = InfectionRepository(session)
    disease = await inf_repo.get_active_disease(message.from_user.id)
    if not disease:
        await message.answer("У вас нет болезни!")
        return
    await message.answer(
        f"🤒 У вас: {disease.disease_type}\n"
        f"Используйте !вакцина или !аптечка для лечения.",
        reply_markup=treatment_keyboard(message.from_user.id)
    )


@router.message(F.text.startswith("!вакцина"))
async def cmd_vaccine(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
    )
    inv_repo = InventoryRepository(session)
    has = await inv_repo.get_item_quantity(user.id, 1)
    if has <= 0:
        await message.answer("У вас нет вакцин! Купите в !магазин.")
        return
    await inv_repo.remove_item(user.id, 1, 1)
    inf_repo = InfectionRepository(session)
    removed = await inf_repo.remove_disease(user.id)
    if removed:
        await message.answer("💉 Вакцина применена! Вы здоровы.")
    else:
        await message.answer("У вас нет болезни.")


@router.message(F.text.startswith("!аптечка"))
async def cmd_medkit(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
    )
    inv_repo = InventoryRepository(session)
    has = await inv_repo.get_item_quantity(user.id, 2)
    if has <= 0:
        await message.answer("У вас нет аптечек! Купите в !магазин.")
        return
    await inv_repo.remove_item(user.id, 2, 1)
    inf_repo = InfectionRepository(session)
    removed = await inf_repo.remove_disease(user.id)
    if removed:
        await message.answer("🏥 Аптечка применена! Вы здоровы.")
    else:
        await message.answer("У вас нет болезни.")


@router.callback_query(F.data.startswith("treat_vaccine:"))
async def cb_treat_vaccine(callback: CallbackQuery, session):
    user_id = int(callback.data.split(":")[1])
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    inv_repo = InventoryRepository(session)
    has = await inv_repo.get_item_quantity(user.id, 1)
    if has <= 0:
        await callback.answer("У вас нет вакцин! Купите в !магазин.", show_alert=True)
        return
    await inv_repo.remove_item(user.id, 1, 1)
    inf_repo = InfectionRepository(session)
    removed = await inf_repo.remove_disease(user.id)
    if removed:
        await callback.answer("💉 Вакцина применена! Вы здоровы.", show_alert=True)
        await callback.message.edit_reply_markup(reply_markup=None)
    else:
        await callback.answer("У вас нет болезни.", show_alert=True)


@router.callback_query(F.data.startswith("treat_medkit:"))
async def cb_treat_medkit(callback: CallbackQuery, session):
    user_id = int(callback.data.split(":")[1])
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    inv_repo = InventoryRepository(session)
    has = await inv_repo.get_item_quantity(user.id, 2)
    if has <= 0:
        await callback.answer("У вас нет аптечек! Купите в !магазин.", show_alert=True)
        return
    await inv_repo.remove_item(user.id, 2, 1)
    inf_repo = InfectionRepository(session)
    removed = await inf_repo.remove_disease(user.id)
    if removed:
        await callback.answer("🏥 Аптечка применена! Вы здоровы.", show_alert=True)
        await callback.message.edit_reply_markup(reply_markup=None)
    else:
        await callback.answer("У вас нет болезни.", show_alert=True)
