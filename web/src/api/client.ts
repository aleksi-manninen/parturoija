import type { PseudonymizeRequest, PseudonymizeResult } from '../types'

class ApiError extends Error {
  constructor(
    public status: number,
    message: string,
  ) {
    super(message)
    this.name = 'ApiError'
  }
}

async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const res = await fetch(url, options)
  if (!res.ok) {
    const body = await res.text().catch(() => 'Unknown error')
    throw new ApiError(res.status, body)
  }
  return res.json() as Promise<T>
}

export async function postPseudonymize(req: PseudonymizeRequest): Promise<PseudonymizeResult> {
  return request<PseudonymizeResult>('/api/pseudonymize', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  })
}

export async function uploadFile(file: File): Promise<string> {
  const formData = new FormData()
  formData.append('file', file)
  const res = await request<{ text: string }>('/api/upload', {
    method: 'POST',
    body: formData,
  })
  return res.text
}
