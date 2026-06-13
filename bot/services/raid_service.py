import random
from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.raid_repo import RaidRepository
from bot.repositories.user_repo import UserRepository
from bot.utils.constants import RAID_BOSSES


class RaidService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.raid_repo = RaidRepository(session)
        self.user_repo = UserRepository(session)

    async def get_or_create_raid(self):
        raid = await self.raid_repo.get_active_raid()
        if not raid:
            boss = random.choice(RAID_BOSSES)
            raid = await self.raid_repo.create_raid(boss["name"], boss["hp"], boss["reward"])
        return raid

    async def attack_boss(self, user, raid_id: int, pathogens: int) -> tuple[bool, str]:
        raid = await self.raid_repo.get_active_raid()
        if not raid or raid.id != raid_id:
            return False, "Рейд не активен!"
        if user.pathogens < pathogens:
            return False, "Недостаточно патогенов!"
        if pathogens <= 0:
            return False, "Укажите количество патогенов!"

        damage = int(pathogens * (1 + user.attack_level * 0.1))
        user.pathogens -= pathogens
        await self.raid_repo.deal_damage(raid_id, user.id, damage)
        await self.session.flush()

        if raid.current_hp <= 0:
            reward = raid.reward_coins // 10
            user.coins += reward
            await self.session.flush()
            return True, (
                f"🐉 **Босс побеждён!**\n\n"
                f"⚔️ Ваш урон: {damage}\n"
                f"💰 Награда: {reward} монет\n"
            )
        return True, (
            f"⚔️ **Атака на босса!**\n\n"
            f"🐉 {raid.name}\n"
            f"❤️ HP: {raid.current_hp}/{raid.max_hp}\n"
            f"⚔️ Ваш урон: {damage}\n"
        )
