from sqlalchemy import Column, BigInteger, Integer, String, Float, ForeignKey, DateTime, func
from bot.db.base import Base


class VirusType(Base):
    __tablename__ = "virus_types"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    rarity = Column(String(50), nullable=False)
    attack_multiplier = Column(Float, default=1.0)
    production_cost = Column(Integer, default=100)
    drop_chance = Column(Float, default=0.5)


class UserVirus(Base):
    __tablename__ = "user_viruses"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    virus_type_id = Column(BigInteger, ForeignKey("virus_types.id"), nullable=False)
    quantity = Column(Integer, default=0)
