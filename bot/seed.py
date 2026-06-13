import asyncio
from bot.db.engine import async_session
from bot.models.virus import VirusType
from bot.models.shop import ShopItem
from bot.models.quest import Quest
from bot.models.achievement import Achievement
from bot.models.research import Research


async def seed_data():
    async with async_session() as session:
        from sqlalchemy import select
        result = await session.execute(select(VirusType).limit(1))
        if result.scalar() is not None:
            print("Seed data already exists, skipping.")
            return

        viruses = [
            VirusType(name="Грипп", rarity="common", attack_multiplier=1.0, production_cost=100, drop_chance=0.5),
            VirusType(name="Корона", rarity="rare", attack_multiplier=1.5, production_cost=250, drop_chance=0.3),
            VirusType(name="Эбола", rarity="epic", attack_multiplier=2.5, production_cost=500, drop_chance=0.12),
            VirusType(name="Чума", rarity="legendary", attack_multiplier=4.0, production_cost=1000, drop_chance=0.06),
            VirusType(name="Т-вирус", rarity="mythical", attack_multiplier=7.0, production_cost=2500, drop_chance=0.02),
        ]
        for v in viruses:
            session.add(v)

        items = [
            ShopItem(name="Вакцина", item_type="vaccine", price=200, description="Снимает лёгкую болезнь"),
            ShopItem(name="Аптечка", item_type="medkit", price=500, description="Снимает среднюю болезнь"),
            ShopItem(name="Бустер атаки", item_type="booster", price=300, description="+50% к атаке на 1 час"),
            ShopItem(name="Бустер защиты", item_type="booster", price=300, description="+50% к защите на 1 час"),
            ShopItem(name="Контейнер вирусов", item_type="container", price=1000, description="Содержит случайный вирус"),
            ShopItem(name="Исследовательский модуль", item_type="research_module", price=750, description="Ускоряет исследования"),
        ]
        for i in items:
            session.add(i)

        quests = [
            Quest(name="Заразить 3 игроков", quest_type="infect", target_value=3, reward_coins=200, reward_exp=100),
            Quest(name="Купить 2 предмета", quest_type="buy", target_value=2, reward_coins=150, reward_exp=75),
            Quest(name="Провести исследование", quest_type="research", target_value=1, reward_coins=300, reward_exp=150),
            Quest(name="Заработать 500 монет", quest_type="earn", target_value=500, reward_coins=250, reward_exp=125),
        ]
        for q in quests:
            session.add(q)

        achievements = [
            Achievement(name="Первое заражение", condition_type="infections", condition_value=1, reward_coins=100, reward_exp=50),
            Achievement(name="10 побед", condition_type="wins", condition_value=10, reward_coins=500, reward_exp=200),
            Achievement(name="100 побед", condition_type="wins", condition_value=100, reward_coins=5000, reward_exp=2000),
            Achievement(name="1000 побед", condition_type="wins", condition_value=1000, reward_coins=50000, reward_exp=20000),
            Achievement(name="Бог вирусов", condition_type="infections", condition_value=500, reward_coins=25000, reward_exp=10000),
            Achievement(name="Лаборатория уровня 10", condition_type="lab_level", condition_value=10, reward_coins=10000, reward_exp=5000),
            Achievement(name="Топ-10 рейтинга", condition_type="top_10", condition_value=1, reward_coins=15000, reward_exp=7500),
        ]
        for a in achievements:
            session.add(a)

        researches = [
            Research(name="Ускоренное производство", cost=2000, time_hours=24, bonus_type="production", bonus_value=1.5),
            Research(name="Усиленные штаммы", cost=3000, time_hours=48, bonus_type="attack", bonus_value=1.3),
            Research(name="Мутации", cost=5000, time_hours=72, bonus_type="mutation", bonus_value=2.0),
            Research(name="Улучшенная защита", cost=4000, time_hours=36, bonus_type="defense", bonus_value=1.4),
            Research(name="Биоинженерия", cost=10000, time_hours=96, bonus_type="all", bonus_value=1.2),
        ]
        for r in researches:
            session.add(r)

        await session.commit()
        print("Seed data created!")


if __name__ == "__main__":
    asyncio.run(seed_data())
