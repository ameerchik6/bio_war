from sqlalchemy import Column, BigInteger, Integer, String, DateTime, func
from bot.db.base import Base


class AdminLog(Base):
    __tablename__ = "admin_logs"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    admin_id = Column(BigInteger, nullable=False)
    action = Column(String(100), nullable=False)
    target_user_id = Column(BigInteger, nullable=True)
    details = Column(String(1000), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
