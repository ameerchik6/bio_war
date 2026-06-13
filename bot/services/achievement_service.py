from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.achievement_repo import AchievementRepository


class AchievementService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.achievement_repo = AchievementRepository(session)

    async def check_achievements(self, user) -> list[str]:
        unlocked = []
        achievements = await self.achievement_repo.get_all_achievements()
        for ach in achievements:
            has = await self.achievement_repo.has_achievement(user.id, ach.id)
            if has:
                continue
            value = self._get_condition_value(user, ach.condition_type)
            if value >= ach.condition_value:
                await self.achievement_repo.unlock(user.id, ach.id)
                user.coins += ach.reward_coins
                user.experience += ach.reward_exp
                unlocked.append(ach.name)
        if unlocked:
            await self.session.flush()
        return unlocked

    def _get_condition_value(self, user, condition_type: str) -> int:
        mapping = {
            "infections": user.infections_count,
            "wins": user.wins,
            "lab_level": user.lab_level,
        }
        return mapping.get(condition_type, 0)
