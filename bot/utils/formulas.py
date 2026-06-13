import random
from bot.utils.constants import (
    BASE_UPGRADE_PRICE, UPGRADE_PRICE_MULTIPLIER,
    VIRUS_RARITIES, DISEASE_CHANCE
)


def calculate_upgrade_price(level: int) -> int:
    return int(BASE_UPGRADE_PRICE * (UPGRADE_PRICE_MULTIPLIER ** level))


def calculate_production_rate(lab_level: int, disease_reduction: int = 0) -> int:
    base = 10
    multiplier = 1.2 ** (lab_level - 1)
    rate = int(base * multiplier)
    return max(1, rate - disease_reduction)


def calculate_pathogens_from_time(hours: float, lab_level: int, disease_reduction: int = 0) -> int:
    rate = calculate_production_rate(lab_level, disease_reduction)
    return int(rate * hours)


def calculate_attack_power(pathogens: int, attack_level: int) -> float:
    return pathogens * (1 + attack_level * 0.1)


def calculate_defense_power(defense_level: int, disease_reduction: int = 0) -> float:
    effective_defense = max(1, defense_level - disease_reduction // 10)
    return effective_defense * 10


def calculate_success_chance(attack_power: float, defense_power: float) -> float:
    total = attack_power + defense_power
    if total == 0:
        return 0.5
    return attack_power / total


def roll_infection(success_chance: float) -> bool:
    return random.random() < success_chance


def roll_virus_rarity() -> str:
    roll = random.random()
    cumulative = 0
    for rarity, data in VIRUS_RARITIES.items():
        cumulative += data["drop_chance"]
        if roll <= cumulative:
            return rarity
    return "common"


def roll_disease_type() -> str:
    roll = random.random()
    if roll < 0.4:
        return "light"
    elif roll < 0.7:
        return "medium"
    elif roll < 0.9:
        return "heavy"
    return "critical"


def calculate_exp_level(experience: int) -> int:
    return max(1, int(experience // 1000) + 1)


def calculate_level_title(level: int) -> str:
    titles = [
        (1, "Новичок"), (5, "Исследователь"), (10, "Учёный"),
        (20, "Биоинженер"), (30, "Вирусолог"), (40, "Мастер"),
        (50, "Легенда"), (75, "Миф"), (100, "Бог"),
    ]
    title = "Новичок"
    for req_level, t in titles:
        if level >= req_level:
            title = t
    return title
