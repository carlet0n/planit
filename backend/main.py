from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List
import os

from . import crud, models, database

database.create_tables()

app = FastAPI(title="Garden Planner API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Garden Planner API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/plants/", response_model=List[models.Plant])
def read_plants(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    plants = crud.get_plants(db, skip=skip, limit=limit)
    return plants

@app.get("/plants/{plant_id}", response_model=models.Plant)
def read_plant(plant_id: int, db: Session = Depends(database.get_db)):
    db_plant = crud.get_plant(db, plant_id=plant_id)
    if db_plant is None:
        raise HTTPException(status_code=404, detail="Plant not found")
    return db_plant

@app.post("/plants/", response_model=models.Plant)
def create_plant(plant: models.PlantCreate, db: Session = Depends(database.get_db)):
    return crud.create_plant(db=db, plant=plant)

@app.get("/surfaces/", response_model=List[models.Surface])
def read_surfaces(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    surfaces = crud.get_surfaces(db, skip=skip, limit=limit)
    return surfaces

@app.post("/surfaces/", response_model=models.Surface)
def create_surface(surface: models.SurfaceCreate, db: Session = Depends(database.get_db)):
    return crud.create_surface(db=db, surface=surface)

@app.get("/layouts/", response_model=List[models.Layout])
def read_layouts(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    layouts = crud.get_layouts(db, skip=skip, limit=limit)
    return layouts

@app.get("/layouts/{layout_id}", response_model=models.Layout)
def read_layout(layout_id: int, db: Session = Depends(database.get_db)):
    db_layout = crud.get_layout(db, layout_id=layout_id)
    if db_layout is None:
        raise HTTPException(status_code=404, detail="Layout not found")
    return db_layout

@app.post("/layouts/", response_model=models.Layout)
def create_layout(layout: models.LayoutCreate, db: Session = Depends(database.get_db)):
    return crud.create_layout(db=db, layout=layout)

@app.put("/layouts/{layout_id}", response_model=models.Layout)
def update_layout(layout_id: int, layout: models.LayoutCreate, db: Session = Depends(database.get_db)):
    db_layout = crud.update_layout(db, layout_id=layout_id, layout=layout)
    if db_layout is None:
        raise HTTPException(status_code=404, detail="Layout not found")
    return db_layout

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)