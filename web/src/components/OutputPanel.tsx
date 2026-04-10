import styled from 'styled-components'
import { spacing } from '@yleisradio/yds-core'
import { Textarea } from '@yleisradio/yds-components-react'
import { EntityTable } from './EntityTable'
import type { PseudonymizeResult } from '../types'

const Panel = styled.div`
  display: flex;
  flex-direction: column;
  gap: ${spacing.SPACING_16};
`

interface OutputPanelProps {
  result: PseudonymizeResult | null
}

export function OutputPanel({ result }: OutputPanelProps) {
  return (
    <Panel>
      <Textarea
        id="output-text"
        label="Pseudonymisoitu teksti"
        rows={16}
        value={result?.pseudonymized_text ?? ''}
        isDisabled={!result}
        onChange={() => {}}
      />
      {result && result.entities.length > 0 && (
        <EntityTable entities={result.entities} />
      )}
      {result && result.entities.length === 0 && (
        <EmptyState>Ei tunnistettuja entiteettejä.</EmptyState>
      )}
    </Panel>
  )
}

const EmptyState = styled.p`
  color: ${({ theme }) => theme.yds.TEXT_MEDIUM_EMPHASIS};
  margin: 0;
`
