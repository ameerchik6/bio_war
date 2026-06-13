from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.quest_repo import QuestRepository


class QuestService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.quest_repo = QuestRepository(session)

    async def get_daily_quests(self):
        return await self.quest_repo.get_daily_quests()

    async def get_user_quests(self, user_id: int):
        return await self.quest_repo.get_user_quests(user_id)

    async def update_progress(self, user_id: int, quest_id: int, progress: int):
        return await self.quest_repo.update_progress(user_id, quest_id, progress)
