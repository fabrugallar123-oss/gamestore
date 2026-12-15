from typing import Annotated

from fastapi import APIRouter, Depends, Path, status
from fastapi_pagination import Page
from sqlmodel import Session

from src.core.database import get_session
from src.models.desarrolladores import (
    DesarrolladorCreate,
    DesarrolladorPublic,
    DesarrolladorUpdate,
)
from src.models.videojuegos import DesarrolladorPublicNested
from src.services import desarrollador_service

router = APIRouter(prefix="/desarrolladores", tags=["Desarrolladores"])

SessionDep = Annotated[Session, Depends(get_session)]
IdPath = Annotated[int, Path(gt=0)]

NOT_FOUND_RESPONSE = {404: {"description": "Desarrollador no encontrado"}}


@router.post(
    "/",
    response_model=DesarrolladorPublic,
    status_code=status.HTTP_201_CREATED,
)
def crear_desarrollador(data: DesarrolladorCreate, session: SessionDep):
    return desarrollador_service.crear_desarrollador(session, data)


@router.get("/", response_model=Page[DesarrolladorPublic])
def listar_desarrolladores(session: SessionDep):
    return desarrollador_service.listar_desarrolladores(session)


@router.get(
    "/{desarrollador_id}",
    response_model=DesarrolladorPublicNested,
    responses=NOT_FOUND_RESPONSE,
)
def obtener_desarrollador(desarrollador_id: IdPath, session: SessionDep):
    return desarrollador_service.obtener_desarrollador(session, desarrollador_id)


@router.put(
    "/{desarrollador_id}",
    response_model=DesarrolladorPublic,
    responses=NOT_FOUND_RESPONSE,
)
def actualizar_desarrollador(
    desarrollador_id: IdPath,
    data: DesarrolladorUpdate,
    session: SessionDep,
):
    return desarrollador_service.actualizar_desarrollador(session, desarrollador_id, data)


@router.delete(
    "/{desarrollador_id}",
    responses={
        **NOT_FOUND_RESPONSE,
        400: {"description": "No se puede borrar: tiene videojuegos asociados"},
    },
)
def borrar_desarrollador(desarrollador_id: IdPath, session: SessionDep):
    return desarrollador_service.borrar_desarrollador(session, desarrollador_id)
