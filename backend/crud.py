from sqlalchemy.orm import Session
from . import database, models

def get_plants(db: Session, skip: int = 0, limit: int = 100):
    return db.query(database.Plant).offset(skip).limit(limit).all()

def get_plant(db: Session, plant_id: int):
    return db.query(database.Plant).filter(database.Plant.id == plant_id).first()

def create_plant(db: Session, plant: models.PlantCreate):
    db_plant = database.Plant(**plant.dict())
    db.add(db_plant)
    db.commit()
    db.refresh(db_plant)
    return db_plant

def get_surfaces(db: Session, skip: int = 0, limit: int = 100):
    return db.query(database.Surface).offset(skip).limit(limit).all()

def get_surface(db: Session, surface_id: int):
    return db.query(database.Surface).filter(database.Surface.id == surface_id).first()

def create_surface(db: Session, surface: models.SurfaceCreate):
    db_surface = database.Surface(**surface.dict())
    db.add(db_surface)
    db.commit()
    db.refresh(db_surface)
    return db_surface

def get_layouts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(database.Layout).offset(skip).limit(limit).all()

def get_layout(db: Session, layout_id: int):
    return db.query(database.Layout).filter(database.Layout.id == layout_id).first()

def create_layout(db: Session, layout: models.LayoutCreate):
    db_layout = database.Layout(**layout.dict())
    db.add(db_layout)
    db.commit()
    db.refresh(db_layout)
    return db_layout

def update_layout(db: Session, layout_id: int, layout: models.LayoutCreate):
    db_layout = db.query(database.Layout).filter(database.Layout.id == layout_id).first()
    if db_layout:
        for key, value in layout.dict().items():
            setattr(db_layout, key, value)
        db.commit()
        db.refresh(db_layout)
    return db_layout