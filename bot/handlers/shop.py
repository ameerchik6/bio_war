from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from bot.services.user_service import UserService
from bot.services.shop_service import ShopService
from bot.utils.keyboards import shop_keyboard
from bot.utils.formatters import format_shop

router = Router()


@router.message(F.text.startswith("!магазин"))
async def cmd_shop(message: Message, session):
    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.from_user.username, message.from_user.first_name
    )
    shop_service = ShopService(session)
    items = await shop_service.get_shop_items()
    await message.answer(format_shop(items), reply_markup=shop_keyboard(message.from_user.id))


@router.message(F.text.startswith("!купить"))
async def cmd_buy(message: Message, session):
    text = message.text or ""
    parts = text.split()
    if len(parts) < 2:
        await message.answer("Используйте: !купить <номер товара>")
        return
    try:
        item_id = int(parts[1])
    except ValueError:
        await message.answer("Укажите номер товара!")
        return

    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.from_user.username, message.from_user.first_name
    )
    shop_service = ShopService(session)
    success, msg = await shop_service.buy_item(user, item_id)
    await message.answer(msg)


@router.message(F.text.startswith("!продать"))
async def cmd_sell(message: Message, session):
    text = message.text or ""
    parts = text.split()
    if len(parts) < 2:
        await message.answer("Используйте: !продать <номер товара>")
        return
    try:
        item_id = int(parts[1])
    except ValueError:
        await message.answer("Укажите номер товара!")
        return

    user_service = UserService(session)
    user = await user_service.get_or_create_user(
        message.from_user.id, message.from_user.username, message.from_user.first_name
    )
    shop_service = ShopService(session)
    success, msg = await shop_service.sell_item(user, item_id)
    await message.answer(msg)
