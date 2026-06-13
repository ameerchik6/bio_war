from sqlalchemy import Column, BigInteger, Integer, String, ForeignKey, DateTime, func
from bot.db.base import Base


class ShopItem(Base):
    __tablename__ = "shop_items"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    item_type = Column(String(50), nullable=False)
    price = Column(Integer, nullable=False)
    stock = Column(Integer, default=-1)
    description = Column(String(500), nullable=True)
    is_active = Column(Integer, default=1)


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    item_id = Column(BigInteger, ForeignKey("shop_items.id"), nullable=False)
    quantity = Column(Integer, default=1)
    total_price = Column(Integer, nullable=False)
    transaction_type = Column(String(20), nullable=False)
    created_at = Column(DateTime, server_default=func.now())
