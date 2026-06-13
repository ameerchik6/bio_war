from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.laboratory import Laboratory


class LaboratoryRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_user_id(self, user_id: int) -> Laboratory | None:
        result = await self.session.execute(
            select(Laboratory).where(Laboratory.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def get_or_create(self, user_id: int) -> Laboratory:
        lab = await self.get_by_user_id(user_id)
        if not lab:
            lab = Laboratory(user_id=user_id)
            self.session.add(lab)
            await self.session.flush()
        return lab

    async def upgrade(self, lab: Laboratory) -> Laboratory:
        lab.level += 1
        lab.production_rate = int(10 * (1.2 ** lab.level))
        await self.session.flush()
        return lab
