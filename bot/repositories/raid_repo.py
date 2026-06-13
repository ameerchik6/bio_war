from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.raid import BossRaid, RaidDamage


class RaidRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_active_raid(self) -> BossRaid | None:
        result = await self.session.execute(
            select(BossRaid).where(BossRaid.is_active == 1)
        )
        return result.scalar_one_or_none()

    async def create_raid(self, name: str, max_hp: int, reward_coins: int = 0) -> BossRaid:
        raid = BossRaid(
            name=name,
            max_hp=max_hp,
            current_hp=max_hp,
            reward_coins=reward_coins,
        )
        self.session.add(raid)
        await self.session.flush()
        return raid

    async def deal_damage(self, raid_id: int, user_id: int, damage: int) -> RaidDamage:
        rd = RaidDamage(raid_id=raid_id, user_id=user_id, damage=damage)
        self.session.add(rd)

        raid = await self.session.get(BossRaid, raid_id)
        if raid:
            raid.current_hp -= damage
            if raid.current_hp <= 0:
                raid.current_hp = 0
                raid.is_active = 0
        await self.session.flush()
        return rd

    async def get_raid_damage(self, raid_id: int) -> list[RaidDamage]:
        result = await self.session.execute(
            select(RaidDamage).where(RaidDamage.raid_id == raid_id)
        )
        return list(result.scalars().all())
