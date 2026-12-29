import os
import sys
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()


class Trip(Base):
    __tablename__ = 'trips'
    id = Column(Integer, primary_key=True)
    car = Column(String)
    year = Column(Integer)
    distance = Column(Float)
    consumption = Column(Float)
    price = Column(Float)
    total = Column(Float)


def db_path():
    base = os.path.dirname(sys.executable if getattr(sys, 'frozen', False)
                           else os.path.abspath(__file__))
    return os.path.join(base, 'fuel.db')


engine = create_engine(f'sqlite:///{db_path()}')
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()

CARS = ['Lada Vesta', 'Kia Rio', 'Hyundai Solaris', 'Toyota Camry', 'Skoda Octavia']
