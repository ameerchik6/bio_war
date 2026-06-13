from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.shop import ShopItem, Transaction


class ShopRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_items(self) -> list[ShopItem]:
        result = await self.session.execute(
            select(ShopItem).where(ShopItem.is_active == 1)
        )
        return list(result.scalars().all())

    async def get_by_id(self, item_id: int) -> ShopItem | None:
        result = await self.session.execute(
            select(ShopItem).where(ShopItem.id == item_id)
        )
        return result.scalar_one_or_none()

    async def create_transaction(self, user_id: int, item_id: int, quantity: int,
                                  total_price: int, transaction_type: str) -> Transaction:
        t = Transaction(
            user_id=user_id,
            item_id=item_id,
            quantity=quantity,
            total_price=total_price,
            transaction_type=transaction_type,
        )
        self.session.add(t)
        await self.session.flush()
        return t
