# `@chamuka/tokens`

Chamuka design tokens. DTCG JSON in `src/tokens` is the source of truth. The build emits:

- `tokens.css` — primitives and shadcn-style semantic variables on `:root`, dark overrides on `.dark` and `[data-theme="dark"]`, plus a Tailwind v4 `@theme` block
- `theme.css` — Tailwind v4 `@theme` with `bg-background` / `text-foreground` utilities
- `preset` — Tailwind v3 preset
- typed JS/TS exports

## Consume

### CSS variables (any stack)

```ts
import "@chamuka/tokens/tokens.css";
```

### Tailwind v4

```css
@import "tailwindcss";
@import "@chamuka/tokens/tokens.css";
@import "@chamuka/tokens/theme.css";
@source "../node_modules/@chamuka/ui/dist/**/*.js";
```

### Tailwind v3

```ts
import type { Config } from "tailwindcss";
import chamuka from "@chamuka/tokens/preset";

export default {
  presets: [chamuka],
  content: ["./src/**/*.{ts,tsx}", "./node_modules/@chamuka/ui/dist/**/*.js"],
  darkMode: ["class"],
} satisfies Config;
```

Import `tokens.css` in the app root so semantic `var(--primary)` colours resolve.

### TypeScript

```ts
import { color, semantic, fontSize } from "@chamuka/tokens";

color.blue; // "#00ADEE"
semantic.light.primary;
```

## Colours

| Token | Hex | Use |
|---|---|---|
| `blue` | `#00ADEE` | Primary fills, with black text |
| `green` | `#22FF37` | Highlights. Never text on light |
| `black` | `#000000` | Text on blue and green |
| `ink` | `#231F20` | Dark ground, text on light |
| `paper` | `#F9F9F9` | Light ground, text on dark |
| `blue-deep` | `#006A94` | Links and small blue text on light |
| `green-deep` | `#0A7A18` | Small green text on light |

## Moving from 0.1 (Daybreak)

Semantic names (`--primary`, `--accent`, `--border` and the rest) are unchanged, so most apps only need the upgrade. Named colours changed:

| Old | New |
|---|---|
| `ember` | `blue`, or `primary` |
| `gold` | `green` |
| `slate` | `blue-deep`, or `accent` |
| `play`, `forest`, `mineral`, `accent-*` | Removed. Products no longer have their own colour |

## Notes

Core `--muted` is the muted text colour (`#575756`). Shadcn’s muted *surface* is `--muted-bg` so the two do not collide. Map Tailwind `muted` to `--muted-bg` (the v3 preset already does this).
