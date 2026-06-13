from sqlalchemy import Column, BigInteger, Integer, String, ForeignKey, DateTime, func
from bot.db.base import Base


class Infection(Base):
    __tablename__ = "infections"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    attacker_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    victim_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    pathogens_used = Column(Integer, nullable=False)
    success = Column(Integer, nullable=False)
    coins_earned = Column(Integer, default=0)
    exp_earned = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())


class Disease(Base):
    __tablename__ = "diseases"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), unique=True, nullable=False)
    disease_type = Column(String(50), nullable=False)
    production_reduction = Column(Integer, default=0)
    defense_reduction = Column(Integer, default=0)
    income_reduction = Column(Integer, default=0)
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
