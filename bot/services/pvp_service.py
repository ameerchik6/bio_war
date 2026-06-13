import random
from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.user_repo import UserRepository
from bot.repositories.infection_repo import InfectionRepository
from bot.repositories.lab_repo import LaboratoryRepository
from bot.utils.formulas import (
    calculate_attack_power, calculate_defense_power,
    calculate_success_chance, roll_infection, roll_disease_type
)
from bot.utils.constants import (
    INFECTION_COINS_REWARD, INFECTION_EXP_REWARD, DISEASE_CHANCE,
    DISEASE_TYPES, MAX_PATHOGENS_PER_ATTACK
)


class PVPService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repo = UserRepository(session)
        self.infection_repo = InfectionRepository(session)
        self.lab_repo = LaboratoryRepository(session)

    async def attack(self, attacker, target, pathogens: int, chat_id: int = None) -> dict:
        if pathogens > attacker.pathogens:
            return {"success": False, "message": "Недостаточно патогенов!"}
        if pathogens > MAX_PATHOGENS_PER_ATTACK:
            return {"success": False, "message": f"Максимум {MAX_PATHOGENS_PER_ATTACK} за атаку!"}
        if attacker.id == target.id:
            return {"success": False, "message": "Нельзя заражать себя!"}

        attack_power = calculate_attack_power(pathogens, attacker.attack_level)
        target_disease = await self.infection_repo.get_active_disease(target.id)
        disease_reduction = target_disease.defense_reduction if target_disease else 0
        defense_power = calculate_defense_power(target.defense_level, disease_reduction)
        success_chance = calculate_success_chance(attack_power, defense_power)
        success = roll_infection(success_chance)

        attacker.pathogens -= pathogens
        await self.session.flush()

        if success:
            coins = INFECTION_COINS_REWARD + random.randint(10, 50)
            exp = INFECTION_EXP_REWARD
            attacker.coins += coins
            attacker.experience += exp
            attacker.wins += 1
            attacker.infections_count += 1
            target.losses += 1

            disease_type = None
            if random.random() < DISEASE_CHANCE:
                disease_type = roll_disease_type()
                disease_data = DISEASE_TYPES[disease_type]
                await self.infection_repo.create_disease(
                    target.id, disease_type, disease_data["duration_hours"]
                )

            await self.infection_repo.create_infection(
                attacker.id, target.id, pathogens, True, coins, exp
            )
            await self.session.flush()

            message = (
                f"🦠 **Заражение успешно!**\n\n"
                f"🎯 Цель: {target.first_name or target.username}\n"
                f"💊 Патогены: {pathogens}\n"
                f"🎲 Шанс: {success_chance:.0%}\n"
                f"💰 Монеты: +{coins}\n"
                f"⭐ Опыт: +{exp}\n"
            )
            if disease_type:
                message += f"🤒 Жертва заражена: {disease_type}\n"
            return {"success": True, "message": message}
        else:
            attacker.losses += 1
            await self.infection_repo.create_infection(
                attacker.id, target.id, pathogens, False
            )
            await self.session.flush()
            return {
                "success": False,
                "message": (
                    f"❌ **Заражение провалилось!**\n\n"
                    f"🎯 Цель: {target.first_name or target.username}\n"
                    f"💊 Патогены: {pathogens}\n"
                    f"🎲 Шанс: {success_chance:.0%}\n"
                )
            }
