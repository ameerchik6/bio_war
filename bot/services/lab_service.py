from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.user_repo import UserRepository
from bot.repositories.lab_repo import LaboratoryRepository
from bot.utils.formulas import calculate_upgrade_price


class LabService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repo = UserRepository(session)
        self.lab_repo = LaboratoryRepository(session)

    async def upgrade_lab(self, user) -> tuple[bool, str]:
        price = calculate_upgrade_price(user.lab_level)
        if user.coins < price:
            return False, f"Нужно {price} монет. У вас {user.coins}."
        user.coins -= price
        user.lab_level += 1
        lab = await self.lab_repo.get_or_create(user.id)
        await self.lab_repo.upgrade(lab)
        await self.session.flush()
        return True, f"Лаборатория улучшена до уровня {user.lab_level}!"

    async def upgrade_attack(self, user) -> tuple[bool, str]:
        price = calculate_upgrade_price(user.attack_level)
        if user.coins < price:
            return False, f"Нужно {price} монет. У вас {user.coins}."
        user.coins -= price
        user.attack_level += 1
        await self.session.flush()
        return True, f"Атака улучшена до уровня {user.attack_level}!"

    async def upgrade_defense(self, user) -> tuple[bool, str]:
        price = calculate_upgrade_price(user.defense_level)
        if user.coins < price:
            return False, f"Нужно {price} монет. У вас {user.coins}."
        user.coins -= price
        user.defense_level += 1
        await self.session.flush()
        return True, f"Защита улучшена до уровня {user.defense_level}!"
