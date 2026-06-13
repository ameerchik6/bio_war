from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.inventory import Item, UserInventory


class InventoryRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_items(self) -> list[Item]:
        result = await self.session.execute(select(Item))
        return list(result.scalars().all())

    async def get_user_inventory(self, user_id: int) -> list[UserInventory]:
        result = await self.session.execute(
            select(UserInventory).where(UserInventory.user_id == user_id)
        )
        return list(result.scalars().all())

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
