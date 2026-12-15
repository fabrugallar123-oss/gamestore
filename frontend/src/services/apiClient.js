import { API_URL } from '../config/env'

export class ApiError extends Error {
  constructor(status, message) {
    super(message)
    this.name = 'ApiError'
    this.status = status
  }
}

async function parseErrorMessage(response) {
  const fallback = `Error ${response.status}`

  try {
    const data = await response.json()

    if (typeof data?.detail === 'string' && data.detail.trim()) {
      return data.detail
    }

    if (Array.isArray(data?.detail) && data.detail.length > 0) {
      const messages = data.detail
        .map((item) => (typeof item === 'string' ? item : item?.msg))
        .filter(Boolean)

      if (messages.length > 0) {
        return messages.join(', ')
      }
    }
  } catch {
    // Response body is not valid JSON
  }

  return fallback
}

export async function apiRequest(path, { method = 'GET', body, headers = {}, signal } = {}) {
  const normalizedPath = path.startsWith('/') ? path : `/${path}`
  const requestHeaders = {
    Accept: 'application/json',
    ...headers,
  }

  let requestBody
  if (body !== undefined) {
    if (!requestHeaders['Content-Type']) {
      requestHeaders['Content-Type'] = 'application/json'
    }
    requestBody = typeof body === 'string' ? body : JSON.stringify(body)
  }

  const response = await fetch(`${API_URL}${normalizedPath}`, {
    method,
    headers: requestHeaders,
    body: requestBody,
    signal,
  })

  if (!response.ok) {
    const message = await parseErrorMessage(response)
    throw new ApiError(response.status, message)
  }

  if (response.status === 204) {
    return null
  }

  return response.json()
}
