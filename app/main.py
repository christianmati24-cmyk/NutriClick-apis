from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from app.core.exception import validation_exception_handler
from app.routes import recetas

app = FastAPI()

app.add_exception_handler(RequestValidationError, validation_exception_handler)

app.include_router(recetas.router)
