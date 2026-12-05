---
name: lac-gioi-pixel-art
description: Create and animate Lạc Giới pixel-art characters using the approved Hỏa Điệp style. Use for character designs, sprite sheets, animation fixes and side-by-side game previews.
---

# Lạc Giới pixel art

Use [the approved Hỏa Điệp sprite](assets/hoa-diep-style.png) as the default rendering reference for new Lạc Giới characters. Use a more specific style reference if the user supplies one. Attach the actual reference image to the image tool when available. A character's own approved master determines their outfit, colors, hair and accessories. Hỏa Điệp establishes the rendering style.

## Design and export

- Use crisp anime chibi proportions, stepped pixel edges, coherent flat color clusters and clear eyes. Choose details that remain visible at game scale. Use a transparent background and keep the complete sprite inside its cell.
- Start with one approved full-body master. For a pose edit, attach that character's master and the pose guide separately. Write what may move and what must stay identical. Inspect the face, neck, shoulder, wrist and joins at game size. Avoid mixing separately generated heads and torsos across a visible seam.
- Lock the character's clothing design across frames, especially collar, cuffs, sash, emblems and hem. Cloth may move with the action. It remains the same garment. Review a sequence together before accepting any local repair.
- Follow the project's canvas and anchor when specified. Otherwise start with a 232 × 232 transparent sprite and a shared foot anchor. Use nearest-neighbor sampling in the preview, preserve hard alpha edges and check the sprite at intended display size.

## Animation

Read [Animation and review](references/animation-and-review.md) for movement, blinking, directional effects, source matching and playable previews. Reuse one stable identity across each sequence. Keep the animation state and timing separate from the image files.

When a user asks for a certain number of frames, preserve all required frames and report the number of distinct drawings, including any reused stills. Matching a frame count does not establish matching poses or timing. Use objective measures and labeled before/after frames for claims about synchronization.

If an image tool is unavailable, use supplied or existing approved art where it supports the request. Describe any remaining visual work without claiming a new drawing was generated. Use the skill only for Lạc Giới character sprites and animation or an explicitly requested application of this style.
