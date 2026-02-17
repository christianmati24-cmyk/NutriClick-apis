from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errores = []

    for error in exc.errors():
        campo = error["loc"][-1]
        errores.append(f"Error en el campo '{campo}'")

    return JSONResponse(
        status_code=422,
        content={
            "error": "Datos invalidos",
            "detalles": errores
        }
    )
