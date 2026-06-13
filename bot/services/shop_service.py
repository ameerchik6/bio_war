from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.shop_repo import ShopRepository
from bot.repositories.user_repo import UserRepository
from bot.repositories.inventory_repo import InventoryRepository


class ShopService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.shop_repo = ShopRepository(session)
        self.user_repo = UserRepository(session)
        self.inventory_repo = InventoryRepository(session)

    async def get_shop_items(self):
        return await self.shop_repo.get_all_items()

    async def buy_item(self, user, item_id: int, quantity: int = 1) -> tuple[bool, str]:
        item = await self.shop_repo.get_by_id(item_id)
        if not item:
            return False, "Товар не найден!"
        total = item.price * quantity
        if user.coins < total:
            return False, f"Нужно {total} монет. У вас {user.coins}."
        user.coins -= total
        await self.inventory_repo.add_item(user.id, item_id, quantity)
        await self.shop_repo.create_transaction(user.id, item_id, quantity, total, "buy")
        await self.session.flush()
        return True, f"Куплено: {item.name} x{quantity} за {total} монет."

    async def sell_item(self, user, item_id: int, quantity: int = 1) -> tuple[bool, str]:
        item = await self.shop_repo.get_by_id(item_id)
        if not item:
            return False, "Товар не найден!"
        has = await self.inventory_repo.get_item_quantity(user.id, item_id)
        if has < quantity:
            return False, f"У вас только {has} шт."
        await self.inventory_repo.remove_item(user.id, item_id, quantity)
        sell_price = int(item.price * 0.5) * quantity
        user.coins += sell_price
        await self.shop_repo.create_transaction(user.id, item_id, quantity, sell_price, "sell")
        await self.session.flush()
        return True, f"Продано: {item.name} x{quantity} за {sell_price} монет."
