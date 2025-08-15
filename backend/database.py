from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

DATABASE_URL = "sqlite:///./garden_planner.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Plant(Base):
    __tablename__ = "plants"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    scientific_name = Column(String)
    plant_type = Column(String)
    sun_requirements = Column(String)
    water_requirements = Column(String)
    hardiness_zones = Column(String)
    mature_height = Column(Float)
    mature_width = Column(Float)
    description = Column(Text)
    companion_plants = Column(Text)

class Surface(Base):
    __tablename__ = "surfaces"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    surface_type = Column(String)
    description = Column(Text)
    default_color = Column(String)

class Layout(Base):
    __tablename__ = "layouts"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    width = Column(Integer)
    height = Column(Integer)
    grid_size = Column(Integer, default=10)
    layout_data = Column(Text)

def create_tables():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()