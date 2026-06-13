from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.alliance_repo import AllianceRepository


class AllianceService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.alliance_repo = AllianceRepository(session)

    async def create_alliance(self, user, name: str) -> tuple[bool, str]:
        existing = await self.alliance_repo.get_by_name(name)
        if existing:
            return False, "Альянс с таким именем уже существует!"
        user_alliance = await self.alliance_repo.get_user_alliance(user.id)
        if user_alliance:
            return False, "Вы уже в альянсе!"
        await self.alliance_repo.create(name, user.id)
        return True, f"Альянс '{name}' создан!"

    async def join_alliance(self, user, alliance_name: str) -> tuple[bool, str]:
        alliance = await self.alliance_repo.get_by_name(alliance_name)
        if not alliance:
            return False, "Альянс не найден!"
        user_alliance = await self.alliance_repo.get_user_alliance(user.id)
        if user_alliance:
            return False, "Вы уже в альянсе!"
        await self.alliance_repo.add_member(alliance.id, user.id)
        return True, f"Вы вступили в '{alliance_name}'!"

    async def leave_alliance(self, user) -> tuple[bool, str]:
        alliance = await self.alliance_repo.get_user_alliance(user.id)
        if not alliance:
            return False, "Вы не в альянсе!"
        if alliance.leader_id == user.id:
            return False, "Лидер не может выйти! Передайте лидерство."
        await self.alliance_repo.remove_member(user.id)
        return True, "Вы покинули альянс."

    async def get_alliance_info(self, user) -> tuple:
        alliance = await self.alliance_repo.get_user_alliance(user.id)
        if not alliance:
            return None, "Вы не в альянсе!"
        members = await self.alliance_repo.get_members(alliance.id)
        return alliance, members
