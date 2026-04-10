import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { YdsThemeProvider, ToastProvider, ToastNotifications } from '@yleisradio/yds-components-react'

// YDS foundation CSS — sets CSS custom properties the theme tokens reference
import '@yleisradio/yds-core/tokens/build/css/_theme-default.css'
import '@yleisradio/yds-core/tokens/build/css/_theme-default-prefers-dark.css'
import '@yleisradio/yds-core/tokens/build/css/_typography.css'
import '@yleisradio/yds-core/tokens/build/css/_spacing.css'
import '@yleisradio/yds-core/tokens/build/css/_border-radius.css'
import '@yleisradio/yds-core/tokens/build/css/_border.css'
import '@yleisradio/yds-core/tokens/build/css/_shadow-default.css'
import '@yleisradio/yds-core/tokens/build/css/_shadow-default-prefers-dark.css'
import '@yleisradio/yds-core/tokens/build/css/_transition.css'
import '@yleisradio/yds-core/tokens/build/css/_colors.css'

import App from './App'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <YdsThemeProvider theme="default">
      <ToastProvider>
        <App />
        <ToastNotifications />
      </ToastProvider>
    </YdsThemeProvider>
  </StrictMode>,
)
