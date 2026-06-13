from sqlalchemy import Column, BigInteger, Integer, String, ForeignKey, DateTime, func
from bot.db.base import Base


class Quest(Base):
    __tablename__ = "quests"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    quest_type = Column(String(50), nullable=False)
    target_value = Column(Integer, nullable=False)
    reward_coins = Column(Integer, default=0)
    reward_exp = Column(Integer, default=0)
    reward_items = Column(String(500), nullable=True)


class UserQuest(Base):
    __tablename__ = "user_quests"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    quest_id = Column(BigInteger, ForeignKey("quests.id"), nullable=False)
    progress = Column(Integer, default=0)
    completed = Column(Integer, default=0)
    assigned_at = Column(DateTime, server_default=func.now())
