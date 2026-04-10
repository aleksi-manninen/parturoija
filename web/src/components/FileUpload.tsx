import { useCallback, useRef, useState } from 'react'
import styled from 'styled-components'
import { spacing, radius, typography } from '@yleisradio/yds-core'
import { FileText } from '@yleisradio/yds-icons-react'

const DropZone = styled.label<{ $isDragOver: boolean }>`
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: ${spacing.SPACING_8};
  padding: ${spacing.SPACING_24};
  border: 2px dashed ${({ theme, $isDragOver }) =>
    $isDragOver ? theme.yds.ACTION_PRIMARY : theme.yds.BORDER};
  border-radius: ${radius.LARGE};
  background: ${({ theme, $isDragOver }) =>
    $isDragOver ? theme.yds.BACKGROUND_VARIANT : 'transparent'};
  cursor: pointer;
  transition: border-color 0.15s, background 0.15s;

  &:hover {
    border-color: ${({ theme }) => theme.yds.ACTION_PRIMARY};
  }
`

const HiddenInput = styled.input`
  display: none;
`

const Label = styled.span`
  color: ${({ theme }) => theme.yds.TEXT_MEDIUM_EMPHASIS};
  font-size: ${typography.DEFAULT_S_FONT_SIZE};
  line-height: ${typography.DEFAULT_S_LINE_HEIGHT};
`

const FileName = styled.span`
  color: ${({ theme }) => theme.yds.TEXT_DEFAULT};
  font-size: ${typography.DEFAULT_S_FONT_SIZE};
  font-weight: 500;
`

const IconWrapper = styled.span`
  color: ${({ theme }) => theme.yds.TEXT_MEDIUM_EMPHASIS};
`

interface FileUploadProps {
  label: string
  accept?: string
  onFile: (file: File) => void
}

export function FileUpload({ label, accept, onFile }: FileUploadProps) {
  const [isDragOver, setIsDragOver] = useState(false)
  const [fileName, setFileName] = useState<string | null>(null)
  const inputRef = useRef<HTMLInputElement>(null)

  const handleFile = useCallback(
    (file: File) => {
      setFileName(file.name)
      onFile(file)
    },
    [onFile],
  )

  const handleDrop = useCallback(
    (e: React.DragEvent) => {
      e.preventDefault()
      setIsDragOver(false)
      const file = e.dataTransfer.files[0]
      if (file) handleFile(file)
    },
    [handleFile],
  )

  const handleChange = useCallback(
    (e: React.ChangeEvent<HTMLInputElement>) => {
      const file = e.target.files?.[0]
      if (file) handleFile(file)
    },
    [handleFile],
  )

  return (
    <DropZone
      $isDragOver={isDragOver}
      onDragOver={(e) => {
        e.preventDefault()
        setIsDragOver(true)
      }}
      onDragLeave={() => setIsDragOver(false)}
      onDrop={handleDrop}
    >
      <HiddenInput
        ref={inputRef}
        type="file"
        accept={accept}
        onChange={handleChange}
      />
      <IconWrapper>
        <FileText width={24} height={24} />
      </IconWrapper>
      {fileName ? (
        <FileName>{fileName}</FileName>
      ) : (
        <Label>{label}</Label>
      )}
    </DropZone>
  )
}
