# `@chamuka/icons`

React components generated from the SVG masters in `brand/svg`. Fills stay as authored. Do not recolour the mark.

```tsx
import { LockupHorizontal, LockupHorizontalOnDark, LockupDrawIt } from "@chamuka/icons";

<LockupHorizontal title="Chamuka" height={32} />
<LockupHorizontalOnDark title="Chamuka" height={32} />
<LockupDrawIt title="Chamuka DrawIt" height={32} />
```

Pass `title` for an accessible name. Without `title`, the SVG is `aria-hidden`.

## What’s generated

- Mark: `Mark`, mono dark and light, and plates (`MarkOnInk`, `MarkOnPaper`, `MarkOnBlue`, `MarkOnGreen`)
- Lockups: horizontal, stacked, mono, and product lockups (DrawIt, FormIt, Play, Waypoint, Vmette), each with an `OnDark` version
- App icons: master, light, and one per product

Diagrams (`donts`, `clear-space`, `min-sizes`) stay in `brand/svg` and are not components.

## Lucide for UI icons

Product chrome (navigation, actions, status) uses [Lucide](https://lucide.dev) at 1.5–2 px stroke, currentColor. Do not redraw the Chamuka mark in Lucide. Do not mix another icon set into product UI.

```tsx
import { Plus } from "lucide-react";
import { IconButton } from "@chamuka/ui";

<IconButton label="Add row">
  <Plus strokeWidth={1.75} />
</IconButton>
```
