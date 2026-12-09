
from sqlalchemy import Column, Integer, String, Float
from database import Base, engine

class Expense(Base):

    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    category = Column(String(50))
    amount = Column(Float)
    date = Column(String(30))

Base.metadata.create_all(engine)
