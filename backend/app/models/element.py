from pydantic import BaseModel, Field
from typing import Dict, Any

class ElementoConfig(BaseModel):
    posicao: str = Field(..., pattern=r"^[A-Z]{1,2}[0-9]+$") # Valida se é A1, B10, etc.
    cor: str
    formato: str

class ElementoJSON(BaseModel):
    id: str
    categoria: str
    tipo: str
    config: ElementoConfig