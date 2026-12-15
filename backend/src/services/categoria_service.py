from fastapi import HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlmodel import Session, select

from src.models.categoria import Categoria, CategoriaCreate, CategoriaPublic, CategoriaUpdate
from src.models.videojuegos import Videojuego


def crear_categoria(session: Session, data: CategoriaCreate) -> Categoria:
    categoria = Categoria.model_validate(data)
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return categoria


def listar_categorias(session: Session) -> Page[CategoriaPublic]:
    query = select(Categoria).order_by(Categoria.id)
    return paginate(session, query)


def obtener_categoria(session: Session, categoria_id: int) -> Categoria:
    categoria = session.get(Categoria, categoria_id)
    if categoria is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoría no encontrada",
        )
    return categoria


def actualizar_categoria(
    session: Session,
    categoria_id: int,
    data: CategoriaUpdate,
) -> Categoria:
    categoria = obtener_categoria(session, categoria_id)
    categoria.sqlmodel_update(data.model_dump(exclude_unset=True))
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return categoria


def borrar_categoria(session: Session, categoria_id: int) -> dict[str, str]:
    categoria = obtener_categoria(session, categoria_id)
    videojuego_asociado = session.exec(
        select(Videojuego).where(Videojuego.categoria_id == categoria_id)
    ).first()
    if videojuego_asociado is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No se puede borrar la categoría: tiene videojuegos asociados",
        )
    session.delete(categoria)
    session.commit()
    return {"detail": "Categoría eliminada correctamente"}
