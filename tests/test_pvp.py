import pytest
from bot.utils.formulas import (
    calculate_attack_power, calculate_defense_power,
    calculate_success_chance, calculate_upgrade_price
)


def test_attack_power():
    power = calculate_attack_power(100, 1)
    assert power > 100


def test_defense_power():
    power = calculate_defense_power(1)
    assert power > 0


def test_success_chance():
    chance = calculate_success_chance(100, 100)
    assert 0.4 <= chance <= 0.6


def test_upgrade_price():
    price = calculate_upgrade_price(1)
    assert price > 0
    price2 = calculate_upgrade_price(2)
    assert price2 > price
