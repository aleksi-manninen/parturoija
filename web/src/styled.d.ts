import 'styled-components'
import type { Theme } from '@yleisradio/yds-core'

declare module 'styled-components' {
  export interface DefaultTheme {
    yds: Theme
  }
}
