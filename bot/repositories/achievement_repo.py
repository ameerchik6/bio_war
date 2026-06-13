from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.achievement import Achievement, UserAchievement


class AchievementRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_achievements(self) -> list[Achievement]:
        result = await self.session.execute(select(Achievement))
        return list(result.scalars().all())

    async def get_user_achievements(self, user_id: int) -> list[UserAchievement]:
        result = await self.session.execute(
            select(UserAchievement).where(UserAchievement.user_id == user_id)
        )
        return list(result.scalars().all())

    async def unlock(self, user_id: int, achievement_id: int) -> UserAchievement:
        ua = UserAchievement(user_id=user_id, achievement_id=achievement_id)
        self.session.add(ua)
        await self.session.flush()
        return ua

    async def has_achievement(self, user_id: int, achievement_id: int) -> bool:
        result = await self.session.execute(
            select(UserAchievement).where(
                UserAchievement.user_id == user_id,
                UserAchievement.achievement_id == achievement_id
            )
        )
        return result.scalar_one_or_none() is not None
