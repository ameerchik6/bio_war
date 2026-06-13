from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.inventory_repo import InventoryRepository


class InventoryService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.inventory_repo = InventoryRepository(session)

    async def get_inventory(self, user_id: int):
        return await self.inventory_repo.get_user_inventory(user_id)
