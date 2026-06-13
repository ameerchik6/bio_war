from sqlalchemy import Column, BigInteger, Integer, String, ForeignKey, DateTime, func
from bot.db.base import Base


class BossRaid(Base):
    __tablename__ = "boss_raids"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    max_hp = Column(Integer, nullable=False)
    current_hp = Column(Integer, nullable=False)
    reward_coins = Column(Integer, default=0)
    reward_items = Column(String(500), nullable=True)
    is_active = Column(Integer, default=1)
    created_at = Column(DateTime, server_default=func.now())
    expires_at = Column(DateTime, nullable=True)


class RaidDamage(Base):
    __tablename__ = "raid_damage"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    raid_id = Column(BigInteger, ForeignKey("boss_raids.id"), nullable=False)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    damage = Column(Integer, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
