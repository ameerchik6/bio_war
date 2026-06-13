from sqlalchemy import Column, BigInteger, Integer, String, ForeignKey, DateTime, func
from bot.db.base import Base


class Alliance(Base):
    __tablename__ = "alliances"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False)
    leader_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    description = Column(String(500), nullable=True)
    total_score = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())


class AllianceMember(Base):
    __tablename__ = "alliance_members"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    alliance_id = Column(BigInteger, ForeignKey("alliances.id"), nullable=False)
    user_id = Column(BigInteger, ForeignKey("users.id"), unique=True, nullable=False)
    role = Column(String(50), default="member")
    joined_at = Column(DateTime, server_default=func.now())
