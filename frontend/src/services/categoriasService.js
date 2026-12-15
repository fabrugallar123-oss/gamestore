import { apiRequest } from './apiClient'

export function getCategorias({ signal } = {}) {
  return apiRequest('/categorias/', { signal })
}
