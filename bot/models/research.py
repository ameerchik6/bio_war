from sqlalchemy import Column, BigInteger, Integer, String, Float, ForeignKey, DateTime, func
from bot.db.base import Base


class Research(Base):
    __tablename__ = "researches"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    cost = Column(Integer, nullable=False)
    time_hours = Column(Integer, nullable=False)
    bonus_type = Column(String(50), nullable=False)
    bonus_value = Column(Float, nullable=False)
    required_research_id = Column(BigInteger, ForeignKey("researches.id"), nullable=True)


class UserResearch(Base):
    __tablename__ = "user_researches"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    research_id = Column(BigInteger, ForeignKey("researches.id"), nullable=False)
    progress = Column(Float, default=0.0)
    completed = Column(Integer, default=0)
    started_at = Column(DateTime, server_default=func.now())
    completed_at = Column(DateTime, nullable=True)
