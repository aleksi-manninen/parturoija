import { useCallback } from 'react'
import styled from 'styled-components'
import { spacing } from '@yleisradio/yds-core'
import { Button, Select, Accordion, AccordionItem } from '@yleisradio/yds-components-react'
import { ThresholdSlider } from './ThresholdSlider'
import { FileUpload } from './FileUpload'

const Panel = styled.div`
  display: flex;
  flex-direction: column;
  gap: ${spacing.SPACING_16};
`

const LANGUAGE_ITEMS = [
  { label: 'Suomi', value: 'fi' },
  { label: 'English', value: 'en' },
]

interface ControlPanelProps {
  language: 'fi' | 'en'
  threshold: number
  isLoading: boolean
  onLanguageChange: (lang: 'fi' | 'en') => void
  onThresholdChange: (val: number) => void
  onDenyListChange: (list: string[]) => void
  onSubmit: () => void
}

export function ControlPanel({
  language,
  threshold,
  isLoading,
  onLanguageChange,
  onThresholdChange,
  onDenyListChange,
  onSubmit,
}: ControlPanelProps) {
  const handleDenyListFile = useCallback(
    async (file: File) => {
      const text = await file.text()
      const terms = text
        .split('\n')
        .map((line) => line.trim())
        .filter((line) => line && !line.startsWith('#'))
      onDenyListChange(terms)
    },
    [onDenyListChange],
  )

  return (
    <Panel>
      <Select
        id="language-select"
        name="language"
        label="Kieli"
        items={LANGUAGE_ITEMS}
        value={language}
        onChange={(e) => onLanguageChange(e.target.value as 'fi' | 'en')}
      />
      <ThresholdSlider value={threshold} onChange={onThresholdChange} />
      <Button
        text="Pseudonymisoi"
        onClick={onSubmit}
        loading={isLoading}
        fullWidth
      />
      <Accordion>
        <AccordionItem title="Lisämääritykset">
          <FileUpload
            label="Kiellettyjen sanojen lista (.txt)"
            accept=".txt"
            onFile={handleDenyListFile}
          />
        </AccordionItem>
      </Accordion>
    </Panel>
  )
}
