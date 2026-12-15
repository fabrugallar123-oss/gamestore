from typing import Annotated

from fastapi import APIRouter, Depends, Path, status
from fastapi_pagination import Page
from sqlmodel import Session

from src.core.database import get_session
from src.models.categoria import (
    CategoriaCreate,
    CategoriaPublic,
    CategoriaUpdate,
)
from src.models.videojuegos import CategoriaPublicNested
from src.services import categoria_service

router = APIRouter(prefix="/categorias", tags=["Categorías"])

SessionDep = Annotated[Session, Depends(get_session)]
IdPath = Annotated[int, Path(gt=0)]

NOT_FOUND_RESPONSE = {404: {"description": "Categoría no encontrada"}}


@router.post(
    "/",
    response_model=CategoriaPublic,
    status_code=status.HTTP_201_CREATED,
)
def crear_categoria(data: CategoriaCreate, session: SessionDep):
    return categoria_service.crear_categoria(session, data)


@router.get("/", response_model=Page[CategoriaPublic])
def listar_categorias(session: SessionDep):
    return categoria_service.listar_categorias(session)


@router.get(
    "/{categoria_id}",
    response_model=CategoriaPublicNested,
    responses=NOT_FOUND_RESPONSE,
)
def obtener_categoria(categoria_id: IdPath, session: SessionDep):
    return categoria_service.obtener_categoria(session, categoria_id)


@router.put(
    "/{categoria_id}",
    response_model=CategoriaPublic,
    responses=NOT_FOUND_RESPONSE,
)
def actualizar_categoria(
    categoria_id: IdPath,
    data: CategoriaUpdate,
    session: SessionDep,
):
    return categoria_service.actualizar_categoria(session, categoria_id, data)


@router.delete(
    "/{categoria_id}",
    responses={
        **NOT_FOUND_RESPONSE,
        400: {"description": "No se puede borrar: tiene videojuegos asociados"},
    },
)
def borrar_categoria(categoria_id: IdPath, session: SessionDep):
    return categoria_service.borrar_categoria(session, categoria_id)
