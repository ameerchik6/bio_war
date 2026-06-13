from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def lab_keyboard(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🔬 Улучшить лабораторию", callback_data=f"lab_upgrade:{user_id}"),
        ],
        [
            InlineKeyboardButton(text="⚔️ Улучшить атаку", callback_data=f"attack_upgrade:{user_id}"),
            InlineKeyboardButton(text="🛡️ Улучшить защиту", callback_data=f"defense_upgrade:{user_id}"),
        ],
    ])


def pvp_keyboard(user_id: int, target_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🦠 Заразить", callback_data=f"infect:{user_id}:{target_id}"),
        ],
    ])


def shop_keyboard(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🛒 Купить", callback_data=f"shop_buy:{user_id}"),
            InlineKeyboardButton(text="💰 Продать", callback_data=f"shop_sell:{user_id}"),
        ],
    ])


def buy_keyboard(user_id: int, item_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Купить", callback_data=f"buy_confirm:{user_id}:{item_id}"),
            InlineKeyboardButton(text="❌ Отмена", callback_data=f"cancel:{user_id}"),
        ],
    ])


def alliance_keyboard(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="➕ Вступить", callback_data=f"alliance_join:{user_id}"),
            InlineKeyboardButton(text="➖ Выйти", callback_data=f"alliance_leave:{user_id}"),
        ],
        [
            InlineKeyboardButton(text="ℹ️ Информация", callback_data=f"alliance_info:{user_id}"),
        ],
    ])


def raid_keyboard(user_id: int, raid_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="⚔️ Атаковать босса", callback_data=f"raid_attack:{user_id}:{raid_id}"),
        ],
    ])


def treatment_keyboard(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="💉 Вакцина", callback_data=f"treat_vaccine:{user_id}"),
            InlineKeyboardButton(text="🏥 Аптечка", callback_data=f"treat_medkit:{user_id}"),
        ],
    ])


def confirm_keyboard(user_id: int, action: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Да", callback_data=f"confirm:{user_id}:{action}"),
            InlineKeyboardButton(text="❌ Нет", callback_data=f"cancel:{user_id}"),
        ],
    ])


def back_keyboard(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="◀️ Назад", callback_data=f"back:{user_id}"),
        ],
    ])


def profile_keyboard(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🔬 Лаборатория", callback_data=f"profile_lab:{user_id}"),
            InlineKeyboardButton(text="📦 Инвентарь", callback_data=f"profile_inventory:{user_id}"),
        ],
        [
            InlineKeyboardButton(text="🛒 Магазин", callback_data=f"profile_shop:{user_id}"),
        ],
    ])


def daily_keyboard(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🎁 Забрать награду", callback_data=f"daily_claim:{user_id}"),
        ],
    ])


def inventory_keyboard(user_id: int, item_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Использовать", callback_data=f"use_item:{user_id}:{item_id}"),
            InlineKeyboardButton(text="🗑️ Выбросить", callback_data=f"drop_item:{user_id}:{item_id}"),
        ],
    ])
