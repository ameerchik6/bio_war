from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.research_repo import ResearchRepository
from bot.repositories.user_repo import UserRepository


class ResearchService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.research_repo = ResearchRepository(session)
        self.user_repo = UserRepository(session)

    async def get_all_researches(self):
        return await self.research_repo.get_all_researches()

    async def get_user_researches(self, user_id: int):
        return await self.research_repo.get_user_researches(user_id)

    async def start_research(self, user, research_id: int) -> tuple[bool, str]:
        research = await self.research_repo.get_by_id(research_id)
        if not research:
            return False, "Исследование не найдено!"
        user_researches = await self.research_repo.get_user_researches(user.id)
        for ur in user_researches:
            if not ur.completed:
                return False, "У вас уже есть незавершённое исследование!"
        if user.coins < research.cost:
            return False, f"Нужно {research.cost} монет. У вас {user.coins}."
        user.coins -= research.cost
        await self.research_repo.start_research(user.id, research_id)
        await self.session.flush()
        return True, f"Исследование '{research.name}' начато! Время: {research.time_hours}ч."

    async def check_completed(self, user_id: int) -> list:
        user_researches = await self.research_repo.get_user_researches(user_id)
        completed = []
        for ur in user_researches:
            if not ur.completed:
                research = await self.research_repo.get_by_id(ur.research_id)
                if research:
                    elapsed = datetime.utcnow() - ur.started_at
                    if elapsed >= timedelta(hours=research.time_hours):
                        await self.research_repo.complete_research(user_id, ur.research_id)
                        completed.append(research)
        await self.session.flush()
        return completed
