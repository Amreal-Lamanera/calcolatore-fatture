/**
 * Client API per Calcolatore Fatture.
 * Usa VITE_API_BASE_URL (default http://localhost:8000).
 */

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000"

export interface ExtractResponse {
  headers: string[]
  rows: Record<string, string>[]
}

export interface CalculateResponse {
  headers: string[]
  rows: Record<string, string | number>[]
}

export interface ApiError {
  ok: false
  error: string
  code?: string
}

export interface ApiSuccess<T> {
  ok: true
  data: T
}

export type ApiResult<T> = ApiSuccess<T> | ApiError

const ERROR_MESSAGES: Record<string, string> = {
  INVALID_IMAGE: "File non valido. Usa JPEG, PNG o WebP (max 10 MB).",
  EXTRACTION_FAILED: "Impossibile estrarre la tabella. Prova con un'immagine più nitida.",
  INVALID_COLUMNS: "Colonne non trovate nella tabella. Verifica la selezione.",
}

function getErrorMessage(detail: string, code?: string): string {
  if (code === "INVALID_COLUMNS" && detail) {
    return detail
  }
  if (code && ERROR_MESSAGES[code]) {
    return ERROR_MESSAGES[code]
  }
  return detail || "Si è verificato un errore."
}

async function handleResponse<T>(res: Response): Promise<ApiResult<T>> {
  const data = await res.json().catch(() => ({}))
  const detail = typeof data?.detail === "string" ? data.detail : ""
  const code = data?.code as string | undefined

  if (!res.ok) {
    return {
      ok: false,
      error: getErrorMessage(detail, code),
      code,
    }
  }

  return { ok: true, data: data as T }
}

/**
 * Estrae tabella da immagine fattura.
 * POST /api/extract (multipart/form-data)
 */
export async function extractTable(file: File): Promise<ApiResult<ExtractResponse>> {
  try {
    const form = new FormData()
    form.append("file", file)

    const res = await fetch(`${API_BASE}/api/extract`, {
      method: "POST",
      body: form,
    })

    return handleResponse<ExtractResponse>(res)
  } catch {
    return {
      ok: false,
      error: "Impossibile contattare il server. Verifica la connessione e riprova.",
    }
  }
}

/**
 * Calcola prezzi con IVA e margine.
 * POST /api/calculate (application/json)
 */
export async function calculateTable(
  table: { headers: string[]; rows: Record<string, string>[] },
  columns: string[],
  ivaPercent: number,
  profitPercent: number
): Promise<ApiResult<CalculateResponse>> {
  try {
    const res = await fetch(`${API_BASE}/api/calculate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        table: { headers: table.headers, rows: table.rows },
        columns,
        iva_percent: ivaPercent,
        profit_percent: profitPercent,
      }),
    })

    return handleResponse<CalculateResponse>(res)
  } catch {
    return {
      ok: false,
      error: "Impossibile contattare il server. Verifica la connessione e riprova.",
    }
  }
}
