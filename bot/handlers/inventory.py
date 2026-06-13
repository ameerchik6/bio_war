from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from bot.services.user_service import UserService
from bot.services.inventory_service import InventoryService
from bot.utils.formatters import format_inventory
from bot.utils.keyboards import inventory_keyboard

router = Router()


@router.message(F.text.startswith("!инвентарь"))
async def cmd_inventory(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.chat.id, message.from_user.username, message.from_user.first_name
    )
    inv_service = InventoryService(session)
    items = await inv_service.get_inventory(user.id)
    if not items:
        await message.answer("📦 Инвентарь пуст.")
        return
    
    text = format_inventory(items)
    await message.answer(text)
    
    for item in items:
        if item.quantity > 0:
            await message.answer(
                f"📦 {item.name} (x{item.quantity})",
                reply_markup=inventory_keyboard(user.telegram_id, item.item_id)
            )


@router.callback_query(F.data.startswith("use_item:"))
async def cb_use_item(callback: CallbackQuery, session):
    parts = callback.data.split(":")
    user_id = int(parts[1])
    item_id = int(parts[2])
    
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    inv_service = InventoryService(session)
    items = await inv_service.get_inventory(user.id)
    item = next((i for i in items if i.item_id == item_id), None)
    if not item:
        await callback.answer("Предмет не найден!", show_alert=True)
        return
    
    await callback.answer(f"Использование {item.name} пока не реализовано", show_alert=True)


@router.callback_query(F.data.startswith("drop_item:"))
async def cb_drop_item(callback: CallbackQuery, session):
    parts = callback.data.split(":")
    user_id = int(parts[1])
    item_id = int(parts[2])
    
    if callback.from_user.id != user_id:
        await callback.answer("Это не ваша кнопка!", show_alert=True)
        return

    user_service = UserService(session)
    user = await user_service.get_user(callback.from_user.id, callback.message.chat.id)
    if not user:
        await callback.answer("Сначала начните игру!", show_alert=True)
        return

    inv_service = InventoryService(session)
    items = await inv_service.get_inventory(user.id)
    item = next((i for i in items if i.item_id == item_id), None)
    if not item:
        await callback.answer("Предмет не найден!", show_alert=True)
        return
    
    await callback.answer(f"Выброс {item.name} пока не реализован", show_alert=True)
