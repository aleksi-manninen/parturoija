import styled from 'styled-components'
import { spacing } from '@yleisradio/yds-core'
import { Textarea } from '@yleisradio/yds-components-react'
import { FileUpload } from './FileUpload'

const Panel = styled.div`
  display: flex;
  flex-direction: column;
  gap: ${spacing.SPACING_16};
`

interface InputPanelProps {
  text: string
  onTextChange: (text: string) => void
  onFileUpload: (file: File) => void
}

export function InputPanel({ text, onTextChange, onFileUpload }: InputPanelProps) {
  return (
    <Panel>
      <Textarea
        id="text-input"
        label="Teksti"
        placeholder="Liitä teksti tähän..."
        rows={16}
        value={text}
        onChange={(e) => onTextChange(e.target.value)}
      />
      <FileUpload
        label="Tai lataa tiedosto (.txt)"
        accept=".txt"
        onFile={onFileUpload}
      />
    </Panel>
  )
}
