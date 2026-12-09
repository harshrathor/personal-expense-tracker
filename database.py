from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///expenses.db")

Base = declarative_base()

Session = sessionmaker(bind=engine)

session = Session()