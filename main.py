from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import *

engine = create_engine('sqlite:///drones.db')

Base.metadata.create_all(engine)

drone = Drone(
    name="Скаут",
    battery=90,
    mission="Исследование Марса",
)

with Session(engine) as session:
    session.add(drone)
    session.commit()
    print(f"Название: {drone.name}")
    print(f"Заряд: {drone.battery}")
    print(f"Миссия: {drone.mission}")