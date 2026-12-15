from fastapi import HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlmodel import Session, col, select

from src.models.categoria import Categoria
from src.models.desarrolladores import Desarrollador
from src.models.videojuegos import (
    Videojuego,
    VideojuegoCreate,
    VideojuegoPublic,
    VideojuegoUpdate,
)


def _validar_fks(
    session: Session,
    categoria_id: int | None,
    desarrolladores_id: int | None,
) -> None:
    """Verifica que la categoría y el desarrollador referenciados existan."""
    if categoria_id is not None:
        if session.get(Categoria, categoria_id) is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"La categoría con id {categoria_id} no existe",
            )
    if desarrolladores_id is not None:
        if session.get(Desarrollador, desarrolladores_id) is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"El desarrollador con id {desarrolladores_id} no existe",
            )


def crear_videojuego(session: Session, data: VideojuegoCreate) -> Videojuego:
    _validar_fks(session, data.categoria_id, data.desarrolladores_id)
    videojuego = Videojuego.model_validate(data)
    session.add(videojuego)
    session.commit()
    session.refresh(videojuego)
    return videojuego


def listar_videojuegos(
    session: Session,
    categoria_id: int | None = None,
    desarrolladores_id: int | None = None,
    nombre: str | None = None,
) -> Page[VideojuegoPublic]:
    query = select(Videojuego).order_by(Videojuego.id)
    if categoria_id is not None:
        query = query.where(Videojuego.categoria_id == categoria_id)
    if desarrolladores_id is not None:
        query = query.where(Videojuego.desarrolladores_id == desarrolladores_id)
    if nombre is not None:
        query = query.where(col(Videojuego.nombre_del_juego).ilike(f"%{nombre}%"))
    return paginate(session, query)


def obtener_videojuego(session: Session, videojuego_id: int) -> Videojuego:
    videojuego = session.get(Videojuego, videojuego_id)
    if videojuego is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Videojuego no encontrado",
        )
    return videojuego


def actualizar_videojuego(
    session: Session,
    videojuego_id: int,
    data: VideojuegoUpdate,
) -> Videojuego:
    videojuego = obtener_videojuego(session, videojuego_id)
    datos = data.model_dump(exclude_unset=True)
    _validar_fks(
        session,
        datos.get("categoria_id"),
        datos.get("desarrolladores_id"),
    )
    videojuego.sqlmodel_update(datos)
    session.add(videojuego)
    session.commit()
    session.refresh(videojuego)
    return videojuego


def borrar_videojuego(session: Session, videojuego_id: int) -> dict[str, str]:
    videojuego = obtener_videojuego(session, videojuego_id)
    session.delete(videojuego)
    session.commit()
    return {"detail": "Videojuego eliminado correctamente"}
