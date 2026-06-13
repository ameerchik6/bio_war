from sqlalchemy.ext.asyncio import AsyncSession


class EconomyService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def transfer(self, sender, receiver, amount: int) -> tuple[bool, str]:
        if sender.coins < amount:
            return False, "Недостаточно монет!"
        if amount <= 0:
            return False, "Сумма должна быть положительной!"
        sender.coins -= amount
        receiver.coins += amount
        await self.session.flush()
        return True, f"Переведено {amount} монет."
