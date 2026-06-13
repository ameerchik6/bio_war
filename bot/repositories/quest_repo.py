from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.quest import Quest, UserQuest


class QuestRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_daily_quests(self) -> list[Quest]:
        result = await self.session.execute(select(Quest).limit(4))
        return list(result.scalars().all())

    async def get_user_quests(self, user_id: int) -> list[UserQuest]:
        result = await self.session.execute(
            select(UserQuest).where(UserQuest.user_id == user_id, UserQuest.completed == 0)
        )
        return list(result.scalars().all())

    async def assign_quest(self, user_id: int, quest_id: int) -> UserQuest:
        uq = UserQuest(user_id=user_id, quest_id=quest_id)
        self.session.add(uq)
        await self.session.flush()
        return uq

    async def update_progress(self, user_id: int, quest_id: int, progress: int) -> UserQuest | None:
        result = await self.session.execute(
            select(UserQuest).where(
                UserQuest.user_id == user_id,
                UserQuest.quest_id == quest_id
            )
        )
        uq = result.scalar_one_or_none()
        if uq:
            uq.progress = progress
            await self.session.flush()
        return uq
