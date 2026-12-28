# Chamuka brand

Chamuka uses the identity created for MTS (Magezi Tech Solutions), adopted in full in December 2026 with the name changed. It replaces Daybreak. The old files are in git history.

**Chamuka Labs is an applied AI lab: we ship AI-native products, put research into practice, and build tools for AI agents.**

## The logo

An icon and a wordmark, always together. The icon may stand alone; the wordmark may not.

- **Icon.** A pyramid of ten bars: six blue above, four green at the base. It stands for technology and community, and for serving the people at the bottom of the pyramid first.
- **Wordmark.** “chamuka”, lowercase, Aller Bold as outlines.

| Ground | Horizontal | Stacked |
|---|---|---|
| White or light | `svg/lockup-horizontal.svg` | `svg/lockup-stacked.svg` |
| Charcoal, black, dark photo | `svg/lockup-horizontal-on-dark.svg` | `svg/lockup-stacked-on-dark.svg` |
| One ink, dark | `svg/lockup-horizontal-mono-dark.svg` | `svg/lockup-stacked-mono-dark.svg` |
| One ink, light | `svg/lockup-horizontal-mono-light.svg` | `svg/lockup-stacked-mono-light.svg` |

- **Products.** The name follows in Clear Sans Regular, same black or white as the wordmark: `svg/lockup-drawit.svg` and `svg/lockup-drawit-on-dark.svg`. The same pattern covers FormIt, Play, Waypoint and Vmette.
- **App icons.** The mark on one of the approved plates: charcoal, white, black, blue or green. On blue and green the mark is all black.
- **Clear space.** 0.31 of the icon height on every side (`svg/clear-space.svg`).
- **Minimum size.** Horizontal 44 mm or 160 px wide. Stacked 37 mm or 135 px wide. Icon 8 mm or 16 px tall (`svg/min-sizes.svg`).
- **Don’ts.** `svg/donts.svg`: no capitals, no other typeface, no stretching, no outlines, no single brand colour, no swapped colours. All black and all white are the only one-colour versions.

## The pattern

`patterns/communities-tile.svg` is a black tile with one rounded corner and two pairs of overlapping circles. `patterns/communities-cluster.svg` is the arrangement of five. Use it large and let it run off an edge. One cluster per layout.

## Folder map

```
brand/
├── source/logo.json    Logo geometry. The one place the shapes are defined
├── scripts/build.py    Generates everything below, and /templates
├── svg/  png/          Logos, app icons, favicons, rule sheets
├── patterns/           Communities tile and cluster
├── print/              Business card, A2 poster, roll-up, sticker sheet
├── fonts/              Clear Sans (Apache-2.0)
├── docs/               Colour, type, voice
├── colors.json         Hex, RGB, CMYK, contrast
└── tokens.css          Snapshot of @chamuka/tokens
```

Start from the SVGs. The PNGs are previews.

## Regenerating

```bash
pip install fonttools brotli uharfbuzz cairosvg
python brand/scripts/build.py
```

Colours are read from `packages/tokens/src/tokens/color.json`. In product UI, use [`@chamuka/icons`](../packages/icons) instead of inlining SVGs.

## Licence and trademarks

Code, tokens and templates are [Apache License 2.0](../LICENSE). Names and logos are not: see [`TRADEMARKS.md`](../TRADEMARKS.md). “From thoughts to form” is DrawIt’s line only.
