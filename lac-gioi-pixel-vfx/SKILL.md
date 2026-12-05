---
name: lac-gioi-pixel-vfx
description: Design and animate layered pixel-art spell effects for Lạc Giới. Use for skill VFX, attacks, impacts, trails, particles, and readable combat effects.
---

# Lạc Giới pixel VFX

Design the effect as a sequence of distinct shapes with their own lifetimes. Start with the action's direction, range, contact point and emotional tone. Use the game's approved palette and camera. Refer to [the layer playbook](references/layer-playbook.md) for a full VFX structure and [the 16-layer example](examples/mua-hoa-vfx.json) for a working cue manifest.

## Build the effect

1. Set four shared cues with the body animation: `anticipation`, `release`, `impact` and `recover`. Use integer milliseconds for a preview. Use game events for release and real contact when integrating gameplay. For a delayed projectile, its impact follows the actual hit.
2. Give each layer one job. Separate the floor cue, energy gathered near the hand or weapon, main moving shape, brief contact flash and fading secondary motion. Add more layers as requested by varying their scale, direction, rhythm and depth. Keep the main attack readable around the character, even at game size.
3. Keep editable sheets, textures or emitters for each layer or logical group. Use nearest sampling for pixel artwork. Animate by pose or controlled steps when it fits the art. Keep any deliberately soft light in a separate layer. If using an image generator, attach actual approved art and request suitable alpha and margins. Inspect those outputs before integrating.
4. Preview the effect at native game size in isolation and with the character. Provide solo layers, speed control, frame stepping and a toggle to compare cost tiers where useful. Disable fine particles and expensive light first on low settings. Preserve aim, danger cues and the main impact.

## Verify and deliver

- Check both facings, multiple targets, repeated casts and cleanup when leaving or cancelling the action. Emit release and contact bursts once. Play the complete recovery and fade before deciding if the effect loops.
- Show an editable layer list, cue times, anchor names, blend modes and the actual preview. Label source art and engine effects separately. Measure runtime performance in the target project before making FPS claims.
- Run `python scripts/check_vfx.py examples/mua-hoa-vfx.json` to validate the sample or replace the path with a new manifest. The script checks cue structure, layer bounds and declared concurrency. It does not score artwork or measure rendering speed.
