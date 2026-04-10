import { useReducer, useCallback } from 'react'
import type { PseudonymizeResult } from '../types'
import { postPseudonymize, uploadFile } from '../api/client'

interface State {
  text: string
  language: 'fi' | 'en'
  threshold: number
  denyList: string[]
  isLoading: boolean
  result: PseudonymizeResult | null
  error: string | null
}

type Action =
  | { type: 'SET_TEXT'; text: string }
  | { type: 'SET_LANGUAGE'; language: 'fi' | 'en' }
  | { type: 'SET_THRESHOLD'; threshold: number }
  | { type: 'SET_DENY_LIST'; denyList: string[] }
  | { type: 'SUBMIT_START' }
  | { type: 'SUBMIT_SUCCESS'; result: PseudonymizeResult }
  | { type: 'SUBMIT_ERROR'; error: string }
  | { type: 'CLEAR_ERROR' }

const initialState: State = {
  text: '',
  language: 'fi',
  threshold: 0.4,
  denyList: [],
  isLoading: false,
  result: null,
  error: null,
}

function reducer(state: State, action: Action): State {
  switch (action.type) {
    case 'SET_TEXT':
      return { ...state, text: action.text }
    case 'SET_LANGUAGE':
      return { ...state, language: action.language }
    case 'SET_THRESHOLD':
      return { ...state, threshold: action.threshold }
    case 'SET_DENY_LIST':
      return { ...state, denyList: action.denyList }
    case 'SUBMIT_START':
      return { ...state, isLoading: true, error: null }
    case 'SUBMIT_SUCCESS':
      return { ...state, isLoading: false, result: action.result }
    case 'SUBMIT_ERROR':
      return { ...state, isLoading: false, error: action.error }
    case 'CLEAR_ERROR':
      return { ...state, error: null }
  }
}

export function usePseudonymize() {
  const [state, dispatch] = useReducer(reducer, initialState)

  const setText = useCallback((text: string) => {
    dispatch({ type: 'SET_TEXT', text })
  }, [])

  const setLanguage = useCallback((language: 'fi' | 'en') => {
    dispatch({ type: 'SET_LANGUAGE', language })
  }, [])

  const setThreshold = useCallback((threshold: number) => {
    dispatch({ type: 'SET_THRESHOLD', threshold })
  }, [])

  const setDenyList = useCallback((denyList: string[]) => {
    dispatch({ type: 'SET_DENY_LIST', denyList })
  }, [])

  const handleSubmit = useCallback(async () => {
    if (!state.text.trim()) {
      dispatch({ type: 'SUBMIT_ERROR', error: 'Syötä teksti ensin.' })
      return
    }

    dispatch({ type: 'SUBMIT_START' })
    try {
      const result = await postPseudonymize({
        text: state.text,
        language: state.language,
        threshold: state.threshold,
        deny_list: state.denyList.length > 0 ? state.denyList : undefined,
      })
      dispatch({ type: 'SUBMIT_SUCCESS', result })
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Tuntematon virhe'
      dispatch({ type: 'SUBMIT_ERROR', error: message })
    }
  }, [state.text, state.language, state.threshold, state.denyList])

  const handleFileUpload = useCallback(async (file: File) => {
    try {
      const text = await uploadFile(file)
      dispatch({ type: 'SET_TEXT', text })
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Tiedoston lataus epäonnistui'
      dispatch({ type: 'SUBMIT_ERROR', error: message })
    }
  }, [])

  const clearError = useCallback(() => {
    dispatch({ type: 'CLEAR_ERROR' })
  }, [])

  return {
    ...state,
    setText,
    setLanguage,
    setThreshold,
    setDenyList,
    handleSubmit,
    handleFileUpload,
    clearError,
  }
}
