from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.infection import Infection, Disease
from datetime import datetime, timedelta


class InfectionRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_infection(self, attacker_id: int, victim_id: int, pathogens_used: int,
                               success: bool, coins_earned: int = 0, exp_earned: int = 0) -> Infection:
        infection = Infection(
            attacker_id=attacker_id,
            victim_id=victim_id,
            pathogens_used=pathogens_used,
            success=1 if success else 0,
            coins_earned=coins_earned,
            exp_earned=exp_earned,
        )
        self.session.add(infection)
        await self.session.flush()
        return infection

    async def create_disease(self, user_id: int, disease_type: str, duration_hours: int) -> Disease:
        now = datetime.utcnow()
        disease = Disease(
            user_id=user_id,
            disease_type=disease_type,
            production_reduction=self._get_reduction(disease_type, "production"),
            defense_reduction=self._get_reduction(disease_type, "defense"),
            income_reduction=self._get_reduction(disease_type, "income"),
            expires_at=now + timedelta(hours=duration_hours),
        )
        self.session.add(disease)
        await self.session.flush()
        return disease

    async def get_active_disease(self, user_id: int) -> Disease | None:
        result = await self.session.execute(
            select(Disease).where(
                Disease.user_id == user_id,
                Disease.expires_at > datetime.utcnow()
            )
        )
        return result.scalar_one_or_none()

    async def remove_disease(self, user_id: int) -> bool:
        disease = await self.get_active_disease(user_id)
        if disease:
            await self.session.delete(disease)
            await self.session.flush()
            return True
        return False

    async def get_infections_count(self, user_id: int) -> int:
        result = await self.session.execute(
            select(func.count(Infection.id)).where(
                Infection.attacker_id == user_id,
                Infection.success == 1
            )
        )
        return result.scalar() or 0

    def _get_reduction(self, disease_type: str, stat: str) -> int:
        reductions = {
            "light": {"production": 10, "defense": 5, "income": 10},
            "medium": {"production": 25, "defense": 15, "income": 25},
            "heavy": {"production": 50, "defense": 30, "income": 50},
            "critical": {"production": 75, "defense": 50, "income": 75},
        }
        return reductions.get(disease_type, {}).get(stat, 0)
