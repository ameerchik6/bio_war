from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.user import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_telegram_id(self, telegram_id: int, chat_id: int = None) -> User | None:
        stmt = select(User).where(User.telegram_id == telegram_id)
        if chat_id is not None:
            stmt = stmt.where(User.chat_id == chat_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_username(self, username: str, chat_id: int = None) -> User | None:
        stmt = select(User).where(User.username == username)
        if chat_id is not None:
            stmt = stmt.where(User.chat_id == chat_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def create(self, telegram_id: int, chat_id: int = None, username: str = None, first_name: str = None) -> User:
        user = User(
            telegram_id=telegram_id,
            chat_id=chat_id,
            username=username,
            first_name=first_name,
        )
        self.session.add(user)
        await self.session.flush()
        return user

    async def get_or_create(self, telegram_id: int, chat_id: int = None, username: str = None, first_name: str = None) -> User:
        user = await self.get_by_telegram_id(telegram_id, chat_id)
        if not user:
            user = await self.create(telegram_id, chat_id, username, first_name)
        return user

    async def update(self, user: User, **kwargs) -> User:
        for key, value in kwargs.items():
            setattr(user, key, value)
        await self.session.flush()
        return user

    async def add_coins(self, user: User, amount: int) -> User:
        user.coins += amount
        await self.session.flush()
        return user

    async def add_experience(self, user: User, amount: int) -> User:
        user.experience += amount
        await self.session.flush()
        return user

    async def add_pathogens(self, user: User, amount: int) -> User:
        user.pathogens += amount
        await self.session.flush()
        return user

    async def get_top_users(self, limit: int = 10, order_by: str = "experience", chat_id: int = None) -> list[User]:
        column = getattr(User, order_by, User.experience)
        stmt = select(User).where(User.is_banned == False)
        if chat_id is not None:
            stmt = stmt.where(User.chat_id == chat_id)
        result = await self.session.execute(stmt.order_by(column.desc()).limit(limit))
        return list(result.scalars().all())

    async def ban_user(self, telegram_id: int, chat_id: int = None) -> bool:
        user = await self.get_by_telegram_id(telegram_id, chat_id)
        if user:
            user.is_banned = True
            await self.session.flush()
            return True
        return False

    async def unban_user(self, telegram_id: int, chat_id: int = None) -> bool:
        user = await self.get_by_telegram_id(telegram_id, chat_id)
        if user:
            user.is_banned = False
            await self.session.flush()
            return True
        return False
