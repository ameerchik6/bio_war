from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.season_repo import SeasonRepository


class SeasonService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.season_repo = SeasonRepository(session)

    async def get_active_season(self):
        return await self.season_repo.get_active_season()

    async def create_season(self, name: str):
        start = datetime.utcnow()
        end = start + timedelta(days=30)
        return await self.season_repo.create_season(name, start, end)
