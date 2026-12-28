from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Drone(Base):
    __tablename__ = 'drone'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    battery = Column(Integer)
    mission = Column(String)

