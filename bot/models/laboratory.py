from sqlalchemy import Column, BigInteger, Integer, ForeignKey, DateTime, func
from bot.db.base import Base


class Laboratory(Base):
    __tablename__ = "laboratories"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), unique=True, nullable=False)
    level = Column(Integer, default=1)
    production_rate = Column(Integer, default=10)
    created_at = Column(DateTime, server_default=func.now())
