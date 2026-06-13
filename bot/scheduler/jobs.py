import random
from datetime import datetime
from sqlalchemy import select
from bot.db.engine import async_session
from bot.models.user import User
from bot.models.laboratory import Laboratory
from bot.utils.formulas import calculate_pathogens_from_time


async def collect_pathogens_job():
    async with async_session() as session:
        result = await session.execute(select(User).where(User.is_banned == False))
        users = result.scalars().all()
        for user in users:
            lab_result = await session.execute(
                select(Laboratory).where(Laboratory.user_id == user.id)
            )
            lab = lab_result.scalar_one_or_none()
            if lab:
                now = datetime.utcnow()
                hours = (now - user.last_pathogen_collect).total_seconds() / 3600
                earned = calculate_pathogens_from_time(hours, lab.level)
                user.pathogens += earned
                user.last_pathogen_collect = now
        await session.commit()


async def spawn_raid_job():
    from bot.models.raid import BossRaid
    async with async_session() as session:
        result = await session.execute(
            select(BossRaid).where(BossRaid.is_active == 1)
        )
        active = result.scalar_one_or_none()
        if not active:
            bosses = [
                ("COVID-Ω", 100000, 10000),
                ("Мега-вирус", 250000, 25000),
                ("Био-катастрофа", 500000, 50000),
            ]
            boss = random.choice(bosses)
            raid = BossRaid(
                name=boss[0],
                max_hp=boss[1],
                current_hp=boss[1],
                reward_coins=boss[2],
                expires_at=datetime.utcnow().replace(hour=23, minute=59, second=59),
            )
            session.add(raid)
            await session.commit()


async def reset_daily_quests_job():
    async with async_session() as session:
        from sqlalchemy import text
        await session.execute(text("DELETE FROM user_quests WHERE completed = 0"))
        await session.commit()
