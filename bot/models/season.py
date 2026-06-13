from sqlalchemy import Column, BigInteger, Integer, String, DateTime, func
from bot.db.base import Base


class Season(Base):
    __tablename__ = "seasons"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    is_active = Column(Integer, default=1)


class SeasonReward(Base):
    __tablename__ = "season_rewards"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    season_id = Column(BigInteger, nullable=False)
    user_id = Column(BigInteger, nullable=False)
    rank = Column(Integer, nullable=False)
    reward_coins = Column(Integer, default=0)
    reward_items = Column(String(500), nullable=True)
