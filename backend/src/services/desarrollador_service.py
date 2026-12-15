from fastapi import HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlmodel import Session, select

from src.models.desarrolladores import (
    Desarrollador,
    DesarrolladorCreate,
    DesarrolladorPublic,
    DesarrolladorUpdate,
)
from src.models.videojuegos import Videojuego


def crear_desarrollador(session: Session, data: DesarrolladorCreate) -> Desarrollador:
    desarrollador = Desarrollador.model_validate(data)
    session.add(desarrollador)
    session.commit()
    session.refresh(desarrollador)
    return desarrollador


def listar_desarrolladores(session: Session) -> Page[DesarrolladorPublic]:
    query = select(Desarrollador).order_by(Desarrollador.id)
    return paginate(session, query)


def obtener_desarrollador(session: Session, desarrollador_id: int) -> Desarrollador:
    desarrollador = session.get(Desarrollador, desarrollador_id)
    if desarrollador is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Desarrollador no encontrado",
        )
    return desarrollador


def actualizar_desarrollador(
    session: Session,
    desarrollador_id: int,
    data: DesarrolladorUpdate,
) -> Desarrollador:
    desarrollador = obtener_desarrollador(session, desarrollador_id)
    desarrollador.sqlmodel_update(data.model_dump(exclude_unset=True))
    session.add(desarrollador)
    session.commit()
    session.refresh(desarrollador)
    return desarrollador


def borrar_desarrollador(session: Session, desarrollador_id: int) -> dict[str, str]:
    desarrollador = obtener_desarrollador(session, desarrollador_id)
    videojuego_asociado = session.exec(
        select(Videojuego).where(Videojuego.desarrolladores_id == desarrollador_id)
    ).first()
    if videojuego_asociado is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No se puede borrar el desarrollador: tiene videojuegos asociados",
        )
    session.delete(desarrollador)
    session.commit()
    return {"detail": "Desarrollador eliminado correctamente"}
