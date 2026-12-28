# Colour

Two bright colours on black, charcoal or near-white. Blue and green are the brand. Everything else is neutral.

Values live in [`packages/tokens`](../../packages/tokens). Product UI uses `@chamuka/tokens`, not copied hex values. Contrast figures are in [`../colors.json`](../colors.json).

| Token | Hex | CMYK | Role |
|---|---|---|---|
| Blue | `#00ADEE` | 100 27 0 7 | Upper six bars of the mark. Primary buttons and fills |
| Green | `#22FF37` | 63 0 100 0 | Lower four bars of the mark. Highlights |
| Black | `#000000` | 0 0 0 100 | Text on blue and green, pattern tiles, mono logo |
| Ink (charcoal) | `#231F20` | | Dark ground, text on light |
| Paper | `#F9F9F9` | | Light ground, text on dark |
| Mist | `#ECECEC` | | Quiet surfaces on light |
| Muted | `#575756` | | Secondary text on light |
| Blue deep | `#006A94` | | Links and small blue text on light |
| Green deep | `#0A7A18` | | Small green text and success on light |

Warning `#FFB020` and danger `#C8141E` are for interface states only.

## Rules

- Text on blue or green is black. White on blue is 2.56:1 and fails.
- Blue and green are never small text on a light ground. Use the deep versions. On charcoal the true colours pass (6.37:1 and 11.97:1).
- Products do not get their own colour. There is one brand.
- Do not add gradients between blue and green to the logo.

## Print

The CMYK values for blue and green come from the original logo guide. That guide lists black as 0 0 0 0, which prints no ink, so it is corrected here to 0 0 0 100. Screen green and blue are brighter than process inks can reach: always proof, and ask the printer about spot colours for large runs. No Pantone matches have been approved yet.
