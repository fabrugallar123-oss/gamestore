import { apiRequest } from './apiClient'

export function getDesarrolladores({ signal } = {}) {
  return apiRequest('/desarrolladores/', { signal })
}
