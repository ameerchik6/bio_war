import pytest
from bot.repositories.user_repo import UserRepository


@pytest.mark.asyncio
async def test_create_user(session):
    repo = UserRepository(session)
    user = await repo.create(123456, "testuser", "Test")
    assert user.telegram_id == 123456
    assert user.username == "testuser"
    assert user.coins == 1000
    assert user.pathogens == 0


@pytest.mark.asyncio
async def test_get_or_create_user(session):
    repo = UserRepository(session)
    user1 = await repo.get_or_create(123456, "testuser", "Test")
    user2 = await repo.get_or_create(123456, "testuser", "Test")
    assert user1.id == user2.id


@pytest.mark.asyncio
async def test_add_coins(session):
    repo = UserRepository(session)
    user = await repo.create(123456)
    await repo.add_coins(user, 500)
    assert user.coins == 1500


@pytest.mark.asyncio
async def test_ban_user(session):
    repo = UserRepository(session)
    await repo.create(123456)
    result = await repo.ban_user(123456)
    assert result is True
    user = await repo.get_by_telegram_id(123456)
    assert user.is_banned is True
