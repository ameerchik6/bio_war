from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.inventory import UserInventory
from bot.models.shop import ShopItem


class InventoryItem:
    def __init__(self, item_id: int, name: str, quantity: int):
        self.item_id = item_id
        self.name = name
        self.quantity = quantity


class InventoryRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_user_inventory(self, user_id: int) -> list[InventoryItem]:
        result = await self.session.execute(
            select(UserInventory).where(UserInventory.user_id == user_id)
        )
        inv_items = list(result.scalars().all())
        if not inv_items:
            return []

        item_ids = [inv.item_id for inv in inv_items]
        shop_result = await self.session.execute(
            select(ShopItem).where(ShopItem.id.in_(item_ids))
        )
        shop_items = {item.id: item for item in shop_result.scalars().all()}

        return [
            InventoryItem(
                item_id=inv.item_id,
                name=shop_items[inv.item_id].name if inv.item_id in shop_items else f"Item #{inv.item_id}",
                quantity=inv.quantity
            )
            for inv in inv_items
        ]

    async def add_item(self, user_id: int, item_id: int, quantity: int = 1) -> UserInventory:
        result = await self.session.execute(
            select(UserInventory).where(
                UserInventory.user_id == user_id,
                UserInventory.item_id == item_id
            )
        )
        inv = result.scalar_one_or_none()
        if inv:
            inv.quantity += quantity
        else:
            inv = UserInventory(user_id=user_id, item_id=item_id, quantity=quantity)
            self.session.add(inv)
        await self.session.flush()
        return inv

    async def remove_item(self, user_id: int, item_id: int, quantity: int = 1) -> bool:
        result = await self.session.execute(
            select(UserInventory).where(
                UserInventory.user_id == user_id,
                UserInventory.item_id == item_id
            )
        )
        inv = result.scalar_one_or_none()
        if inv and inv.quantity >= quantity:
            inv.quantity -= quantity
            await self.session.flush()
            return True
        return False

    async def get_item_quantity(self, user_id: int, item_id: int) -> int:
        result = await self.session.execute(
            select(UserInventory.quantity).where(
                UserInventory.user_id == user_id,
                UserInventory.item_id == item_id
            )
        )
        qty = result.scalar_one_or_none()
        return qty or 0
