export interface EntityRow {
  type: string
  original: string
  placeholder: string
}

export interface PseudonymizeResult {
  pseudonymized_text: string
  entities: EntityRow[]
  mapping: Record<string, unknown>
}

export interface PseudonymizeRequest {
  text: string
  language: 'fi' | 'en'
  threshold: number
  deny_list?: string[]
}
