from pydantic import BaseModel
from typing import List, Optional

class Zona(BaseModel):
    nombre: str
    plusvalia: float
    servicios: float
    inseguridad: float
    lat: Optional[float] = None
    lng: Optional[float] = None
    coordenadas: Optional[List[List[float]]] = None
    radio: Optional[int] = None
