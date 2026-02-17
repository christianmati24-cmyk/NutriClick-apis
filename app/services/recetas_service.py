from app.core.db import recetas_db
from fastapi import HTTPException

def list_recetas(limit: int, offset: int):
    response = recetas_db.select("*").range(offset, offset + limit - 1).execute()
    return {
        "total": len(response.data),
        "items": response.data
    }

def get_receta(receta_id):
    response = recetas_db.select("*").eq("id", str(receta_id)).execute()

    if not response.data:
        raise HTTPException(status_code=404, detail="Receta no encontrada")

    return {"item": response.data[0]}

def create_receta(data: dict):
    response = recetas_db.insert(data).execute()
    return {"item": response.data[0]}

def update_receta(receta_id, data: dict):
    response = recetas_db.update(data).eq("id", str(receta_id)).execute()

    if not response.data:
        raise HTTPException(status_code=404, detail="Receta no encontrada")

    return {"item": response.data[0]}

def delete_receta(receta_id):
    response = recetas_db.delete().eq("id", str(receta_id)).execute()

    if not response.data:
        raise HTTPException(status_code=404, detail="Receta no encontrada")

    return {"mensaje": "Receta eliminada correctamente"}
