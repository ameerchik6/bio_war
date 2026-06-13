from sqlalchemy import Column, BigInteger, Integer, String, DateTime, Boolean, Sequence, UniqueConstraint, func
from bot.db.base import Base


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        UniqueConstraint("telegram_id", "chat_id", name="uq_user_telegram_chat"),
    )

    id = Column(BigInteger, Sequence("users_id_seq"), primary_key=True)
    telegram_id = Column(BigInteger, nullable=False, index=True)
    chat_id = Column(BigInteger, nullable=True, index=True)
    username = Column(String(255), nullable=True)
    first_name = Column(String(255), nullable=True)
    lab_level = Column(Integer, default=1)
    attack_level = Column(Integer, default=1)
    defense_level = Column(Integer, default=1)
    pathogens = Column(Integer, default=0)
    coins = Column(Integer, default=1000)
    biomaterial = Column(Integer, default=0)
    crystals = Column(Integer, default=0)
    experience = Column(Integer, default=0)
    wins = Column(Integer, default=0)
    losses = Column(Integer, default=0)
    infections_count = Column(Integer, default=0)
    last_pathogen_collect = Column(DateTime, server_default=func.now())
    daily_streak = Column(Integer, default=0)
    last_daily = Column(DateTime, nullable=True)
    is_banned = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
