import styled from 'styled-components'
import { spacing, radius, typography } from '@yleisradio/yds-core'
import { Tag } from '@yleisradio/yds-components-react'
import type { EntityRow } from '../types'

const Wrapper = styled.div`
  overflow-x: auto;
`

const SectionTitle = styled.h3`
  color: ${({ theme }) => theme.yds.TEXT_DEFAULT};
  font-size: ${typography.DEFAULT_M_BOLD_FONT_SIZE};
  font-weight: ${typography.DEFAULT_M_BOLD_FONT_WEIGHT};
  line-height: ${typography.DEFAULT_M_BOLD_LINE_HEIGHT};
  margin: 0 0 ${spacing.SPACING_12};
`

const Table = styled.table`
  width: 100%;
  border-collapse: collapse;
`

const Th = styled.th`
  text-align: left;
  padding: ${spacing.SPACING_8} ${spacing.SPACING_12};
  color: ${({ theme }) => theme.yds.TEXT_MEDIUM_EMPHASIS};
  font-size: ${typography.DEFAULT_S_FONT_SIZE};
  font-weight: ${typography.DEFAULT_S_BOLD_FONT_WEIGHT};
  border-bottom: 1px solid ${({ theme }) => theme.yds.BORDER};
`

const Td = styled.td`
  padding: ${spacing.SPACING_8} ${spacing.SPACING_12};
  color: ${({ theme }) => theme.yds.TEXT_DEFAULT};
  font-size: ${typography.DEFAULT_S_FONT_SIZE};
  border-bottom: 1px solid ${({ theme }) => theme.yds.BORDER};
`

const PlaceholderCell = styled(Td)`
  font-family: monospace;
  background: ${({ theme }) => theme.yds.BACKGROUND_VARIANT};
  border-radius: ${radius.SMALL};
`

interface EntityTableProps {
  entities: EntityRow[]
}

export function EntityTable({ entities }: EntityTableProps) {
  return (
    <Wrapper>
      <SectionTitle>Tunnistetut entiteetit</SectionTitle>
      <Table>
        <thead>
          <tr>
            <Th>Tyyppi</Th>
            <Th>Alkuperäinen</Th>
            <Th>Korvaus</Th>
          </tr>
        </thead>
        <tbody>
          {entities.map((entity, i) => (
            <tr key={i}>
              <Td>
                <Tag size="sm">{entity.type}</Tag>
              </Td>
              <Td>{entity.original}</Td>
              <PlaceholderCell>{entity.placeholder}</PlaceholderCell>
            </tr>
          ))}
        </tbody>
      </Table>
    </Wrapper>
  )
}
