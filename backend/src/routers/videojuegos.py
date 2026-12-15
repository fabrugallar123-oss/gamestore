from typing import Annotated

from fastapi import APIRouter, Depends, Path, Query, status
from fastapi_pagination import Page
from sqlmodel import Session

from src.core.database import get_session
from src.models.videojuegos import (
    VideojuegoCreate,
    VideojuegoPublic,
    VideojuegoPublicNested,
    VideojuegoUpdate,
)
from src.services import videojuego_service

router = APIRouter(prefix="/videojuegos", tags=["Videojuegos"])

SessionDep = Annotated[Session, Depends(get_session)]
IdPath = Annotated[int, Path(gt=0)]

NOT_FOUND_RESPONSE = {404: {"description": "Videojuego no encontrado"}}
FK_NOT_FOUND_RESPONSE = {
    404: {"description": "Categoría o desarrollador no encontrado"}
}


@router.post(
    "/",
    response_model=VideojuegoPublic,
    status_code=status.HTTP_201_CREATED,
    responses=FK_NOT_FOUND_RESPONSE,
)
def crear_videojuego(data: VideojuegoCreate, session: SessionDep):
    return videojuego_service.crear_videojuego(session, data)


@router.get("/", response_model=Page[VideojuegoPublic])
def listar_videojuegos(
    session: SessionDep,
    categoria_id: Annotated[int | None, Query(gt=0)] = None,
    desarrolladores_id: Annotated[int | None, Query(gt=0)] = None,
    nombre: Annotated[str | None, Query(min_length=1)] = None,
):
    return videojuego_service.listar_videojuegos(
        session,
        categoria_id=categoria_id,
        desarrolladores_id=desarrolladores_id,
        nombre=nombre,
    )


@router.get(
    "/{videojuego_id}",
    response_model=VideojuegoPublicNested,
    responses=NOT_FOUND_RESPONSE,
)
def obtener_videojuego(videojuego_id: IdPath, session: SessionDep):
    return videojuego_service.obtener_videojuego(session, videojuego_id)


@router.put(
    "/{videojuego_id}",
    response_model=VideojuegoPublic,
    responses={**NOT_FOUND_RESPONSE, **FK_NOT_FOUND_RESPONSE},
)
def actualizar_videojuego(
    videojuego_id: IdPath,
    data: VideojuegoUpdate,
    session: SessionDep,
):
    return videojuego_service.actualizar_videojuego(session, videojuego_id, data)


@router.delete(
    "/{videojuego_id}",
    responses=NOT_FOUND_RESPONSE,
)
def borrar_videojuego(videojuego_id: IdPath, session: SessionDep):
    return videojuego_service.borrar_videojuego(session, videojuego_id)
