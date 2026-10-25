# Prompt Recipes

Use these as starting structures. Replace bracketed values with the actual project constraints and include the approved mockup or anchor image as a reference.

## Transparent asset sheet

```text
Create a production-ready 2D game asset sheet on a fully transparent canvas.

Visual reference: preserve the art direction, palette, outline language, lighting, materials, camera, and proportions from the supplied approved reference.

Contents: exactly [COUNT] isolated assets arranged in [COLUMNS] columns by [ROWS] rows, in this order from left to right and top to bottom:
[ORDERED ASSET LIST]

Each asset must remain entirely inside its own equal invisible slot with generous transparent padding. Keep related assets at a consistent visual scale.

No drawn grid, labels, captions, scenery, backdrop, overlap, cropping, cast shadows, floor shadows, frames, or decorative elements outside the requested assets. Do not merge neighboring assets. Output a transparent PNG.
```

## Character animation strip

```text
Using the supplied approved character as the identity and style anchor, create one production-ready [ACTION] animation strip with exactly [FRAME COUNT] frames in a single horizontal row on a transparent canvas.

Preserve the same character identity, silhouette family, facial features, costume, palette, outline width, proportions, facing direction, camera, and lighting in every frame. Use one shared scale and bottom-center ground anchor. Each frame must fit entirely inside an equal invisible slot.

Show a readable motion progression with no duplicated pose. No scenery, ground shadow, text, frame border, grid line, overlap, or cropped body parts.
```

## UI chrome sheet

```text
Create a transparent game UI chrome sheet matching the supplied gameplay reference. Include exactly [LIST] in a [COLUMNS] by [ROWS] invisible slot layout.

Panels and buttons must contain no text, numbers, glyphs, icons, or baked-in labels unless explicitly listed. Keep borders and corners suitable for 9-slice scaling. Use consistent material, bevel, outline, lighting, and corner language. No cast shadows outside each component's reusable bounds.
```

## Corrective edit

```text
Edit only [TARGET AREA OR DEFECT]. Preserve every other design decision as closely as possible, including silhouette, pose, layout, transparency, palette, outline, scale, and neighboring assets. Do not redesign the sheet or add content.
```

## Prompt checklist

Include the constraints that materially apply:

- exact count and reading order
- exact rows and columns
- transparent canvas
- same approved reference and style invariants
- intended game perspective and rendered size
- no text, grid, background, overlap, crop, or cast shadow
- common scale and anchor for animated or aligned assets
- explicit exception for intentional soft-alpha VFX
