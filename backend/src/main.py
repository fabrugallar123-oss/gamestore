from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi_pagination import add_pagination

from src.core.config import settings
from src.routers.categoria import router as categoria_router
from src.routers.desarrolladores import router as desarrolladores_router
from src.routers.videojuegos import router as videojuegos_router

app = FastAPI(
    title="GameStore API",
    description=(
        "API de GameStore – EFI PP1 Python. "
        "Expone CRUD paginado de categorías, desarrolladores y videojuegos."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(categoria_router)
app.include_router(desarrolladores_router)
app.include_router(videojuegos_router)

add_pagination(app)
