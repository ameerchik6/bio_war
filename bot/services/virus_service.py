import random
from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.virus_repo import VirusRepository


class VirusService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.virus_repo = VirusRepository(session)

    async def get_user_viruses(self, user_id: int):
        return await self.virus_repo.get_user_viruses(user_id)

    async def mutate_virus(self, user) -> tuple[bool, str]:
        viruses = await self.virus_repo.get_user_viruses(user.id)
        if not viruses:
            return False, "У вас нет вирусов для мутации!"
        if user.crystals < 10:
            return False, "Нужно 10 кристаллов мутаций!"
        user.crystals -= 10
        effects = ["attack", "defense", "production", "research_speed"]
        effect = random.choice(effects)
        value = random.randint(1, 5)
        await self.session.flush()
        return True, (
            f"🧬 **Мутация завершена!**\n\n"
            f"✨ Эффект: +{value} к {effect}\n"
        )
