import styled from 'styled-components'
import { spacing, radius, typography } from '@yleisradio/yds-core'

const Wrapper = styled.div`
  display: flex;
  flex-direction: column;
  gap: ${spacing.SPACING_4};
`

const LabelRow = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: baseline;
`

const Label = styled.label`
  color: ${({ theme }) => theme.yds.TEXT_DEFAULT};
  font-size: ${typography.DEFAULT_S_FONT_SIZE};
  font-weight: ${typography.DEFAULT_S_BOLD_FONT_WEIGHT};
  line-height: ${typography.DEFAULT_S_LINE_HEIGHT};
`

const Value = styled.span`
  color: ${({ theme }) => theme.yds.TEXT_MEDIUM_EMPHASIS};
  font-size: ${typography.DEFAULT_S_FONT_SIZE};
  font-variant-numeric: tabular-nums;
`

const Slider = styled.input`
  -webkit-appearance: none;
  appearance: none;
  width: 100%;
  height: 6px;
  border-radius: ${radius.SMALL};
  background: ${({ theme }) => theme.yds.BORDER};
  outline: none;

  &::-webkit-slider-thumb {
    -webkit-appearance: none;
    appearance: none;
    width: 20px;
    height: 20px;
    border-radius: 50%;
    background: ${({ theme }) => theme.yds.ACTION_PRIMARY};
    cursor: pointer;
    border: 2px solid ${({ theme }) => theme.yds.BACKGROUND};
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.15);
  }

  &::-moz-range-thumb {
    width: 20px;
    height: 20px;
    border-radius: 50%;
    background: ${({ theme }) => theme.yds.ACTION_PRIMARY};
    cursor: pointer;
    border: 2px solid ${({ theme }) => theme.yds.BACKGROUND};
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.15);
  }

  &:focus-visible {
    outline: 2px solid ${({ theme }) => theme.yds.BORDER_PRIMARY_FOCUS};
    outline-offset: 2px;
  }
`

interface ThresholdSliderProps {
  value: number
  onChange: (value: number) => void
}

export function ThresholdSlider({ value, onChange }: ThresholdSliderProps) {
  return (
    <Wrapper>
      <LabelRow>
        <Label htmlFor="threshold-slider">Tunnistuskynnys</Label>
        <Value>{value.toFixed(2)}</Value>
      </LabelRow>
      <Slider
        id="threshold-slider"
        type="range"
        min={0.1}
        max={1.0}
        step={0.05}
        value={value}
        onChange={(e) => onChange(parseFloat(e.target.value))}
      />
    </Wrapper>
  )
}
