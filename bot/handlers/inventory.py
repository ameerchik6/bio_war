from aiogram import Router, F
from aiogram.types import Message
from bot.services.user_service import UserService
from bot.services.inventory_service import InventoryService
from bot.utils.formatters import format_inventory

router = Router()


@router.message(F.text.startswith("!инвентарь"))
async def cmd_inventory(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.from_user.username, message.from_user.first_name
    )
    inv_service = InventoryService(session)
    items = await inv_service.get_inventory(user.id)
    await message.answer(format_inventory(items))
