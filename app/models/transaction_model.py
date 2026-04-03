from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.core.database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    type = Column(String)
    category = Column(String)

    user_id = Column(Integer, ForeignKey("users.id"))