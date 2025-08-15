from pydantic import BaseModel
from typing import Optional, List

class PlantBase(BaseModel):
    name: str
    scientific_name: Optional[str] = None
    plant_type: str
    sun_requirements: str
    water_requirements: str
    hardiness_zones: str
    mature_height: Optional[float] = None
    mature_width: Optional[float] = None
    description: Optional[str] = None
    companion_plants: Optional[str] = None

class PlantCreate(PlantBase):
    pass

class Plant(PlantBase):
    id: int
    
    class Config:
        from_attributes = True

class SurfaceBase(BaseModel):
    name: str
    surface_type: str
    description: Optional[str] = None
    default_color: str

class SurfaceCreate(SurfaceBase):
    pass

class Surface(SurfaceBase):
    id: int
    
    class Config:
        from_attributes = True

class LayoutBase(BaseModel):
    name: str
    width: int
    height: int
    grid_size: int = 10
    layout_data: Optional[str] = None

class LayoutCreate(LayoutBase):
    pass

class Layout(LayoutBase):
    id: int
    
    class Config:
        from_attributes = True