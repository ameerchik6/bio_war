from aiogram import Router, F
from aiogram.types import Message
from bot.services.user_service import UserService
from bot.repositories.infection_repo import InfectionRepository
from bot.repositories.inventory_repo import InventoryRepository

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
        f"Используйте !вакцина или !аптечка для лечения."
    )


@router.message(F.text.startswith("!вакцина"))
async def cmd_vaccine(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.from_user.username, message.from_user.first_name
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
        message.from_user.id, message.from_user.username, message.from_user.first_name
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
