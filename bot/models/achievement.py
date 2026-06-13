from sqlalchemy import Column, BigInteger, Integer, String, ForeignKey, DateTime, func
from bot.db.base import Base


class Achievement(Base):
    __tablename__ = "achievements"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    condition_type = Column(String(50), nullable=False)
    condition_value = Column(Integer, nullable=False)
    reward_coins = Column(Integer, default=0)
    reward_exp = Column(Integer, default=0)


class UserAchievement(Base):
    __tablename__ = "user_achievements"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    achievement_id = Column(BigInteger, ForeignKey("achievements.id"), nullable=False)
    unlocked_at = Column(DateTime, server_default=func.now())
