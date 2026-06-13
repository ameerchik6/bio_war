import random
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.user_repo import UserRepository


class DailyService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repo = UserRepository(session)

    async def claim_daily(self, user) -> tuple[bool, str]:
        now = datetime.utcnow()
        if user.last_daily:
            diff = (now - user.last_daily).total_seconds()
            if diff < 86400:
                remaining = 86400 - diff
                hours = int(remaining // 3600)
                minutes = int((remaining % 3600) // 60)
                return False, f"Ежедневка доступна через {hours}ч {minutes}м."

        if user.last_daily:
            diff = (now - user.last_daily).total_seconds()
            if diff < 172800:
                user.daily_streak += 1
            else:
                user.daily_streak = 1
        else:
            user.daily_streak = 1

        base_coins = 100
        streak_bonus = min(user.daily_streak * 10, 200)
        coins = base_coins + streak_bonus + random.randint(0, 50)
        pathogens = 50 + user.daily_streak * 10

        user.coins += coins
        user.pathogens += pathogens
        user.last_daily = now
        await self.session.flush()

        return True, (
            f"🎁 **Ежедневная награда!**\n\n"
            f"💰 Монеты: +{coins}\n"
            f"🦠 Патогены: +{pathogens}\n"
            f"🔥 Серия: {user.daily_streak} дней\n"
        )
