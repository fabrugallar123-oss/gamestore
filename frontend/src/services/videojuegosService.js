import { apiRequest } from './apiClient'

export function getVideojuegos(
  { nombre, categoriaId, desarrolladorId, size = 100 } = {},
  { signal } = {},
) {
  const params = new URLSearchParams()

  if (size !== undefined && size !== null) {
    params.set('size', String(size))
  }

  if (nombre && nombre.trim()) {
    params.set('nombre', nombre.trim())
  }

  if (categoriaId) {
    params.set('categoria_id', String(categoriaId))
  }

  if (desarrolladorId) {
    params.set('desarrolladores_id', String(desarrolladorId))
  }

  const query = params.toString()
  return apiRequest(`/videojuegos/${query ? `?${query}` : ''}`, { signal })
}

export function getVideojuegoById(id, { signal } = {}) {
  return apiRequest(`/videojuegos/${encodeURIComponent(id)}`, { signal })
}

export function createVideojuego(payload, { signal } = {}) {
  return apiRequest('/videojuegos/', {
    method: 'POST',
    body: payload,
    signal,
  })
}

export function deleteVideojuego(id, { signal } = {}) {
  return apiRequest(`/videojuegos/${encodeURIComponent(id)}`, {
    method: 'DELETE',
    signal,
  })
}
