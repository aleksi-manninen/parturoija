import styled, { createGlobalStyle } from 'styled-components'
import { spacing, typography, typographyTokens } from '@yleisradio/yds-core'
import { useToast } from '@yleisradio/yds-components-react'
import { usePseudonymize } from './hooks/usePseudonymize'
import { InputPanel } from './components/InputPanel'
import { ControlPanel } from './components/ControlPanel'
import { OutputPanel } from './components/OutputPanel'
import { useEffect } from 'react'

const GlobalStyle = createGlobalStyle`
  *, *::before, *::after {
    box-sizing: border-box;
    margin: 0;
  }

  body {
    font-family: '${typographyTokens.FONT_FAMILY_DEFAULT}', 'Open Sans', sans-serif;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
    background: ${({ theme }) => theme.yds.BACKGROUND};
    color: ${({ theme }) => theme.yds.TEXT_DEFAULT};
  }
`

const PageWrapper = styled.div`
  min-height: 100vh;
  background: ${({ theme }) => theme.yds.BACKGROUND};
  padding: ${spacing.SPACING_32} ${spacing.SPACING_24};
`

const Header = styled.header`
  max-width: 1400px;
  margin: 0 auto ${spacing.SPACING_32};
`

const Title = styled.h1`
  color: ${({ theme }) => theme.yds.TEXT_DEFAULT};
  font-size: ${typography.DEFAULT_3XL_BOLD_FONT_SIZE};
  font-weight: ${typography.DEFAULT_3XL_BOLD_FONT_WEIGHT};
  line-height: ${typography.DEFAULT_3XL_BOLD_LINE_HEIGHT};
  margin: 0 0 ${spacing.SPACING_8};
`

const Description = styled.p`
  color: ${({ theme }) => theme.yds.TEXT_MEDIUM_EMPHASIS};
  font-size: ${typography.DEFAULT_M_FONT_SIZE};
  line-height: ${typography.DEFAULT_M_LINE_HEIGHT};
  margin: 0;
`

const MainLayout = styled.main`
  display: grid;
  grid-template-columns: 2fr 1fr 2fr;
  gap: ${spacing.SPACING_24};
  max-width: 1400px;
  margin: 0 auto;

  @media (max-width: 900px) {
    grid-template-columns: 1fr;
  }
`

export default function App() {
  const {
    text,
    language,
    threshold,
    isLoading,
    result,
    error,
    setText,
    setLanguage,
    setThreshold,
    setDenyList,
    handleSubmit,
    handleFileUpload,
    clearError,
  } = usePseudonymize()

  const toast = useToast()

  useEffect(() => {
    if (error) {
      toast({ level: 'error', duration: 5000, children: error })
      clearError()
    }
  }, [error, toast, clearError])

  return (
    <PageWrapper>
      <GlobalStyle />
      <Header>
        <Title>Parturoija</Title>
        <Description>
          Pseudonymisoi henkilötiedot tekstistä ennen analyysiä.
          Korvaa nimet, paikat ja muut tunnisteet tunnisteilla kuten [HENKILÖ-1].
          Syötä teksti tai lataa tiedosto, valitse kieli ja paina Pseudonymisoi.
        </Description>
      </Header>
      <MainLayout>
        <InputPanel
          text={text}
          onTextChange={setText}
          onFileUpload={handleFileUpload}
        />
        <ControlPanel
          language={language}
          threshold={threshold}
          isLoading={isLoading}
          onLanguageChange={setLanguage}
          onThresholdChange={setThreshold}
          onDenyListChange={setDenyList}
          onSubmit={handleSubmit}
        />
        <OutputPanel result={result} />
      </MainLayout>
    </PageWrapper>
  )
}
