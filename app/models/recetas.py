from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime

class RecetaCreate(BaseModel):
    nombre: str = Field(min_length=1)
    descripcion: str = Field(min_length=1)
    ingredientes: str = Field(min_length=1)
    procedimiento: str = Field(min_length=1)

class RecetaUpdate(BaseModel):
    nombre: str | None = None
    descripcion: str | None = None
    ingredientes: str | None = None
    procedimiento: str | None = None

class RecetaOut(BaseModel):
    id: UUID
    nombre: str
    descripcion: str
    ingredientes: str
    procedimiento: str
    created_at: datetime

class OneRecetaOut(BaseModel):
    item: RecetaOut
