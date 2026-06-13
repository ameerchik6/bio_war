import pytest
from bot.repositories.lab_repo import LaboratoryRepository


@pytest.mark.asyncio
async def test_get_or_create_lab(session):
    repo = LaboratoryRepository(session)
    lab = await repo.get_or_create(1)
    assert lab.level == 1
    assert lab.production_rate == 10


@pytest.mark.asyncio
async def test_upgrade_lab(session):
    repo = LaboratoryRepository(session)
    lab = await repo.get_or_create(1)
    await repo.upgrade(lab)
    assert lab.level == 2
    assert lab.production_rate > 10
