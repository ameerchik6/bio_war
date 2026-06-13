from sqlalchemy import Column, BigInteger, Integer, String, ForeignKey, DateTime, func
from bot.db.base import Base


class UserInventory(Base):
    __tablename__ = "user_inventory"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    item_id = Column(BigInteger, ForeignKey("shop_items.id"), nullable=False)
    quantity = Column(Integer, default=0)
