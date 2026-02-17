from fastapi import APIRouter, Query
from uuid import UUID
from app.models.recetas import RecetaCreate, RecetaUpdate, OneRecetaOut
from app.services.recetas_service import (
    list_recetas,
    get_receta,
    create_receta,
    update_receta,
    delete_receta
)

router = APIRouter(prefix="/recetas")

@router.get("/", name="listar_recetas")
def listar(limit: int = Query(10, ge=1), offset: int = Query(0, ge=0)):
    return list_recetas(limit, offset)

@router.get("/{receta_id}", response_model=OneRecetaOut)
def obtener(receta_id: UUID):
    return get_receta(receta_id)

@router.post("/", response_model=OneRecetaOut)
def crear(body: RecetaCreate):
    return create_receta(body.model_dump())

@router.put("/{receta_id}", response_model=OneRecetaOut)
def actualizar(receta_id: UUID, body: RecetaUpdate):
    return update_receta(receta_id, body.model_dump(exclude_none=True))

@router.delete("/{receta_id}")
def eliminar(receta_id: UUID):
    return delete_receta(receta_id)
