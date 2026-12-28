---
"@chamuka/tokens": minor
"@chamuka/ui": minor
"@chamuka/icons": minor
---

Replace Daybreak with the Chamuka identity adopted from MTS: blue, green, black and charcoal, Clear Sans, and the pyramid mark.

Breaking, by name:

- Tokens: `ember`, `gold`, `slate`, `play`, `forest`, `mineral` and `accent-*` product colours are removed. `blue`, `green`, `black`, `blue-deep` and `green-deep` are added. Semantic names are unchanged. See the table in the tokens README.
- Icons: `MarkSimple`, `Wordmark`, `MarkOnCream`, `MarkOnEmber` and `MarkOnSlate` are removed. `MarkOnInk`, `MarkOnPaper`, `MarkOnBlue`, `MarkOnGreen`, `AppIconLight` and `OnDark` versions of every lockup are added.
- Fix: dark mode set by `ThemeProvider`, or by `.dark` on any element below the root, now changes Tailwind v4 colours. Before, they stayed light.
- UI: links, link buttons, checked controls and spinners use `accent` instead of `primary`, because brand blue is too light for text on a light ground. Tooltips invert with the theme.
