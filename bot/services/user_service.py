from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.user_repo import UserRepository
from bot.repositories.lab_repo import LaboratoryRepository
from bot.models.user import User
from bot.utils.formulas import calculate_pathogens_from_time


class UserService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repo = UserRepository(session)
        self.lab_repo = LaboratoryRepository(session)

    async def get_or_create_user(self, telegram_id: int, chat_id: int = None, username: str = None, first_name: str = None) -> User:
        return await self.user_repo.get_or_create(telegram_id, chat_id, username, first_name)

    async def collect_pathogens(self, user: User) -> int:
        lab = await self.lab_repo.get_or_create(user.id)
        now = datetime.utcnow()
        hours = (now - user.last_pathogen_collect).total_seconds() / 3600
        earned = calculate_pathogens_from_time(hours, lab.level)
        user.pathogens += earned
        user.last_pathogen_collect = now
        await self.session.flush()
        return earned

    async def add_coins(self, user: User, amount: int) -> User:
        return await self.user_repo.add_coins(user, amount)

    async def add_experience(self, user: User, amount: int) -> User:
        return await self.user_repo.add_experience(user, amount)

    async def is_banned(self, telegram_id: int, chat_id: int = None) -> bool:
        user = await self.user_repo.get_by_telegram_id(telegram_id, chat_id)
        return user.is_banned if user else False

    async def get_user(self, telegram_id: int, chat_id: int = None) -> User | None:
        return await self.user_repo.get_by_telegram_id(telegram_id, chat_id)

    async def get_user_by_username(self, username: str, chat_id: int = None) -> User | None:
        return await self.user_repo.get_by_username(username, chat_id)
