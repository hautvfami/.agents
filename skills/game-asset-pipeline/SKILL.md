---
name: game-asset-pipeline
description: Generate or refine consistent 2D game assets from gameplay mockups and visual references, including characters, items, UI panels, buttons, icons, VFX, and sprite sheets. Use when Codex should create transparent asset sheets, split them into engine-ready files, repair alpha edges, or keep a game asset library visually consistent. Do not use for ordinary app UI coding without generated artwork.
---

# Game Asset Pipeline

## Goal

Turn an approved game visual direction into consistent, reusable, transparent assets while minimizing generation drift and wasted image generations.

Use the available image-generation tool for generation and editing. Use deterministic code for slicing, naming, trimming, padding, and alpha cleanup. Do not claim an asset is game-ready until the individual exports have been inspected at their intended display size.

## Choose the starting point

- If no visual direction exists, generate a complete gameplay mockup first. Treat it as concept/reference art, not as the final asset source.
- If a mockup or approved asset exists, use it as the style anchor. Reuse the same anchor for later generations instead of chaining each new output as the next reference.
- If existing shipped art must be matched, inspect the actual files and in-game scale before generating replacements.
- Before generating, inventory the required assets and separate them by production behavior: characters, static props/items, UI chrome, text/logo artwork, backgrounds, tiles, or VFX.

## Generate coherent sheets

Prefer one focused sheet per asset family. A sheet is useful because assets generated together tend to share palette, outline, lighting, material language, and proportions.

For each sheet, define:

- exact asset count and names
- exact rows and columns
- camera angle and facing direction
- relative scale rules
- slot padding and silhouette clearance
- whether soft alpha is allowed
- intended rendered size in the game

Ask for a fully transparent canvas by default. Require isolated assets inside equal invisible slots, with no drawn grid, labels, scenery, overlap, cropping, cast shadows, or unexplained glow. Do not mix unrelated families on one sheet merely to fill space.

Read [references/prompt-recipes.md](references/prompt-recipes.md) when composing a generation or edit prompt.

## Prefer native transparency

Request native transparent PNG output whenever the image tool supports it. Preserve intentional soft alpha for smoke, hair, glass, magic, particles, and antialiased edges.

Use a solid chroma background only as a fallback when transparency generation fails or when edge reconstruction needs a controlled background. Choose a background color absent from the assets. A chroma fallback must use color-to-alpha reconstruction, not a binary color deletion, so mixed edge pixels become partially transparent without retaining a colored fringe.

The helper `scripts/color_to_alpha.py` performs deterministic color-to-alpha reconstruction for a known solid background. Inspect its result; foreground/background separation is mathematically underdetermined for colors close to the key color.

```bash
python3 <skill-dir>/scripts/color_to_alpha.py sheet-solid.png sheet-alpha.png \
  --background FF00FF
```

## Split deterministically

Prefer slot-based slicing over connected-component detection. A single asset may contain detached pieces, holes, particles, or disjoint decoration that connected-component logic would split incorrectly.

Use `scripts/split_asset_sheet.py` when the sheet has equal rows and columns. It crops each slot, optionally trims transparent margins, adds consistent padding, writes individual PNGs, and emits a JSON manifest.

```bash
python3 <skill-dir>/scripts/split_asset_sheet.py sheet-alpha.png output/assets \
  --rows 3 \
  --columns 4 \
  --names player_idle,player_hit,coin,gem,button_play,button_pause,panel_small,panel_large,heart,star,smoke,spark \
  --padding 8
```

When generated artwork drifts across the ideal slot boundary, add
`--adaptive-cuts`. The splitter scans alpha occupancy along every y row, then
scans x columns separately inside each discovered row band. It moves every
nominal cut into a nearby transparent valley, trims the remaining transparent
padding, and avoids forcing differently sized rows to share one x boundary.
Inspect `column_edges_by_row` and `row_edges` in the manifest. Use fixed cuts
for animation frames or other assets that require an identical logical canvas.

```bash
python3 <skill-dir>/scripts/split_asset_sheet.py sheet-alpha.png output/assets \
  --rows 2 --columns 2 \
  --names logo,chapter_badge,primary_button,secondary_button \
  --adaptive-cuts --padding 8 --alpha-threshold 8
```

Both helpers require Pillow. If it is unavailable, ask before installing dependencies into the user's environment.

After slicing:

- keep a common logical canvas or anchor when assets must align in animation or gameplay
- use bottom-center anchors for grounded characters unless the project requires another convention
- never independently rescale animation frames
- leave enough transparent padding for VFX and motion overshoot
- use stable semantic filenames matching the asset inventory

## Asset-specific rules

### Characters and animation

Start from one approved character frame. Generate a full action strip in one request rather than independent frames. Lock identity, silhouette, costume, palette, facing direction, frame count, slot layout, scale, and anchor. Preview the animation before replacing shipped assets.

### Items and icons

Keep perspective, light direction, outline width, and visual mass consistent. Inspect at actual HUD or inventory size; details that disappear at runtime should be simplified.

### UI panels and buttons

Generate chrome without ordinary interface text. Render localized labels in the engine. Separate icon, panel, and label layers. Design stretchable frames for 9-slice use and verify corners do not distort.

### Lettering and logos

AI-generated text is appropriate for bespoke logo art only when the exact spelling has been verified. Keep normal menus, counters, dialog text, and button labels as real text for accessibility, localization, and responsive layout.

### VFX

Use separate sheets because VFX often require soft alpha, additive blending, wider padding, and different trimming rules. Do not remove faint intentional pixels as background noise.

### Pixel art

Judge cluster structure, palette, and frame-to-frame pixel density at native resolution. Avoid smooth resampling; use nearest-neighbor scaling and clean stray semi-transparent pixels unless the chosen pixel-art style intentionally uses them.

## Quality gates

Before integrating assets, verify:

- transparent regions actually have alpha, not a checkerboard or painted background
- no colored fringe, dirty RGB edge, unwanted shadow, grid line, label, or neighboring-slot fragment remains
- palette, outline, lighting, perspective, and material language match the style anchor
- scale and anchor are consistent across related assets
- silhouettes remain readable at the intended rendered size
- UI text is separated from reusable chrome
- filenames and the generated manifest match project references
- a contact sheet or in-engine preview has been visually inspected

When only static inspection was performed, say so; generation and file checks do not prove the final appearance in the running game.

## Delivery

Report:

- the anchor/reference used
- the sheet layout and generation constraints
- whether native transparency or chroma fallback was used
- where the source sheet, individual exports, and manifest were saved
- what was visually inspected and what still requires in-engine validation
