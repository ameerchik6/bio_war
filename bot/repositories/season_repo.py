from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.season import Season, SeasonReward


class SeasonRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_active_season(self) -> Season | None:
        result = await self.session.execute(
            select(Season).where(Season.is_active == 1)
        )
        return result.scalar_one_or_none()

    async def create_season(self, name: str, start_date, end_date) -> Season:
        season = Season(name=name, start_date=start_date, end_date=end_date)
        self.session.add(season)
        await self.session.flush()
        return season

    async def end_season(self, season_id: int) -> None:
        season = await self.session.get(Season, season_id)
        if season:
            season.is_active = 0
            await self.session.flush()
