from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.user_repo import UserRepository
from bot.models.admin_log import AdminLog


class AdminService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repo = UserRepository(session)

    async def give_money(self, admin_id: int, target_telegram_id: int, amount: int, chat_id: int = None) -> tuple[bool, str]:
        user = await self.user_repo.get_by_telegram_id(target_telegram_id, chat_id)
        if not user:
            return False, "Игрок не найден!"
        user.coins += amount
        await self._log(admin_id, "give_money", target_telegram_id, f"+{amount} монет")
        await self.session.flush()
        return True, f"Выдано {amount} монет игроку {target_telegram_id}."

    async def ban_user(self, admin_id: int, target_telegram_id: int, chat_id: int = None) -> tuple[bool, str]:
        result = await self.user_repo.ban_user(target_telegram_id, chat_id)
        if result:
            await self._log(admin_id, "ban", target_telegram_id)
            await self.session.flush()
            return True, f"Игрок {target_telegram_id} забанен."
        return False, "Игрок не найден!"

    async def unban_user(self, admin_id: int, target_telegram_id: int, chat_id: int = None) -> tuple[bool, str]:
        result = await self.user_repo.unban_user(target_telegram_id, chat_id)
        if result:
            await self._log(admin_id, "unban", target_telegram_id)
            await self.session.flush()
            return True, f"Игрок {target_telegram_id} разбанен."
        return False, "Игрок не найден!"

    async def _log(self, admin_id: int, action: str, target_id: int = None, details: str = None):
        log = AdminLog(
            admin_id=admin_id,
            action=action,
            target_user_id=target_id,
            details=details,
        )
        self.session.add(log)
