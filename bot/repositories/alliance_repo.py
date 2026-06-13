from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.alliance import Alliance, AllianceMember


class AllianceRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, name: str, leader_id: int) -> Alliance:
        alliance = Alliance(name=name, leader_id=leader_id)
        self.session.add(alliance)
        await self.session.flush()
        member = AllianceMember(alliance_id=alliance.id, user_id=leader_id, role="leader")
        self.session.add(member)
        await self.session.flush()
        return alliance

    async def get_by_name(self, name: str) -> Alliance | None:
        result = await self.session.execute(
            select(Alliance).where(Alliance.name == name)
        )
        return result.scalar_one_or_none()

    async def get_by_id(self, alliance_id: int) -> Alliance | None:
        result = await self.session.execute(
            select(Alliance).where(Alliance.id == alliance_id)
        )
        return result.scalar_one_or_none()

    async def get_user_alliance(self, user_id: int) -> Alliance | None:
        result = await self.session.execute(
            select(Alliance)
            .join(AllianceMember, Alliance.id == AllianceMember.alliance_id)
            .where(AllianceMember.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def get_members(self, alliance_id: int) -> list[AllianceMember]:
        result = await self.session.execute(
            select(AllianceMember).where(AllianceMember.alliance_id == alliance_id)
        )
        return list(result.scalars().all())

    async def add_member(self, alliance_id: int, user_id: int) -> AllianceMember:
        member = AllianceMember(alliance_id=alliance_id, user_id=user_id)
        self.session.add(member)
        await self.session.flush()
        return member

    async def remove_member(self, user_id: int) -> bool:
        result = await self.session.execute(
            select(AllianceMember).where(AllianceMember.user_id == user_id)
        )
        member = result.scalar_one_or_none()
        if member:
            await self.session.delete(member)
            await self.session.flush()
            return True
        return False

    async def get_top_alliances(self, limit: int = 10) -> list[Alliance]:
        result = await self.session.execute(
            select(Alliance).order_by(Alliance.total_score.desc()).limit(limit)
        )
        return list(result.scalars().all())
