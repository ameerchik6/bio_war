START_LAB_LEVEL = 1
START_ATTACK = 1
START_DEFENSE = 1
START_PATHOGENS = 0
START_COINS = 1000
START_EXP = 0
BASE_PATHOGEN_RATE = 10
PATHOGEN_MULTIPLIER_PER_LEVEL = 1.2

BASE_UPGRADE_PRICE = 500
UPGRADE_PRICE_MULTIPLIER = 1.35

VIRUS_RARITIES = {
    "common": {"multiplier": 1.0, "cost": 100, "drop_chance": 0.5},
    "rare": {"multiplier": 1.5, "cost": 250, "drop_chance": 0.3},
    "epic": {"multiplier": 2.5, "cost": 500, "drop_chance": 0.12},
    "legendary": {"multiplier": 4.0, "cost": 1000, "drop_chance": 0.06},
    "mythical": {"multiplier": 7.0, "cost": 2500, "drop_chance": 0.02},
}

DISEASE_TYPES = {
    "light": {"duration_hours": 6, "production": 10, "defense": 5, "income": 10},
    "medium": {"duration_hours": 12, "production": 25, "defense": 15, "income": 25},
    "heavy": {"duration_hours": 24, "production": 50, "defense": 30, "income": 50},
    "critical": {"duration_hours": 48, "production": 75, "defense": 50, "income": 75},
}

INFECTION_COINS_REWARD = 50
INFECTION_EXP_REWARD = 25
DISEASE_CHANCE = 0.6

COMMAND_COOLDOWN = 2
ATTACK_COOLDOWN = 30
MAX_PATHOGENS_PER_ATTACK = 1000

RAID_BOSSES = [
    {"name": "COVID-Ω", "hp": 100000, "reward": 10000},
    {"name": "Мега-вирус", "hp": 250000, "reward": 25000},
    {"name": "Био-катастрофа", "hp": 500000, "reward": 50000},
]
