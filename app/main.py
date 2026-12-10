from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles

from app.models.database import init_db
from app.routers.errors import validation_exception_handler
from app.routers.objects import router as objects_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="FindIt", lifespan=lifespan)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.include_router(objects_router)
app.mount("/", StaticFiles(directory="app/static", html=True), name="static")
