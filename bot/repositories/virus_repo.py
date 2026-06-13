from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.virus import VirusType, UserVirus


class VirusRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_types(self) -> list[VirusType]:
        result = await self.session.execute(select(VirusType))
        return list(result.scalars().all())

    async def get_by_rarity(self, rarity: str) -> VirusType | None:
        result = await self.session.execute(
            select(VirusType).where(VirusType.rarity == rarity)
        )
        return result.scalar_one_or_none()

    async def get_user_viruses(self, user_id: int) -> list[UserVirus]:
        result = await self.session.execute(
            select(UserVirus).where(UserVirus.user_id == user_id)
        )
        return list(result.scalars().all())

    async def add_virus(self, user_id: int, virus_type_id: int, quantity: int = 1) -> UserVirus:
        result = await self.session.execute(
            select(UserVirus).where(
                UserVirus.user_id == user_id,
                UserVirus.virus_type_id == virus_type_id
            )
        )
        user_virus = result.scalar_one_or_none()
        if user_virus:
            user_virus.quantity += quantity
        else:
            user_virus = UserVirus(
                user_id=user_id,
                virus_type_id=virus_type_id,
                quantity=quantity
            )
            self.session.add(user_virus)
        await self.session.flush()
        return user_virus
