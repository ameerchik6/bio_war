from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.research import Research, UserResearch


class ResearchRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_researches(self) -> list[Research]:
        result = await self.session.execute(select(Research))
        return list(result.scalars().all())

    async def get_by_id(self, research_id: int) -> Research | None:
        result = await self.session.execute(
            select(Research).where(Research.id == research_id)
        )
        return result.scalar_one_or_none()

    async def get_user_researches(self, user_id: int) -> list[UserResearch]:
        result = await self.session.execute(
            select(UserResearch).where(UserResearch.user_id == user_id)
        )
        return list(result.scalars().all())

    async def start_research(self, user_id: int, research_id: int) -> UserResearch:
        ur = UserResearch(user_id=user_id, research_id=research_id)
        self.session.add(ur)
        await self.session.flush()
        return ur

    async def complete_research(self, user_id: int, research_id: int) -> UserResearch | None:
        from datetime import datetime
        result = await self.session.execute(
            select(UserResearch).where(
                UserResearch.user_id == user_id,
                UserResearch.research_id == research_id
            )
        )
        ur = result.scalar_one_or_none()
        if ur:
            ur.completed = 1
            ur.completed_at = datetime.utcnow()
            await self.session.flush()
        return ur
