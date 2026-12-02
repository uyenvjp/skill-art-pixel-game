---
name: anime-pixel-sprite
description: Create original Japanese anime chibi pixel-art character sprites in the Thanh Ngoc style from a character description or image. Use for requests to render new characters or poses in this specific coarse-pixel style.
---

# Anime Pixel Sprite

Use [the approved Thanh Ngoc sprite](assets/thanh-ngoc.png) as the default style reference. Resolve its path relative to this skill directory and attach the actual PNG to the image tool. A style reference explicitly chosen by the user takes precedence.

- For a new character, use Thanh Ngoc for pixel treatment, proportions, and shading. Use the user's character image or description for identity, outfit, colors, and props.
- For a new pose or view, also attach the approved image of that character as an identity reference. Keep costume details, relative proportions, and recognizability consistent across poses. Follow the requested pose and camera.
- If the image tool accepts several references, name each role in the prompt. For one input slot, prioritize the identity image for pose edits and the style image for text-only character designs.

Default to one full-body sprite, around two and a half heads tall, with clear stepped pixels, dark outlines, compact flat color clusters, sparse shading, and bright anime eyes with square highlights. Preserve the subject's own palette and silhouette. Frame the entire subject and props with room at the edges. Ask the image tool for real transparency unless the user specifies a backdrop.

Use built-in ImageGen with the references. Inspect the returned image for identity, framing, legibility and alpha before delivery. Save the selected PNG to the requested destination or workspace output folder.

For a game import request, confirm the requested dimensions from project assets when available. In the absence of a project convention, about 110 native pixels of character height is a starting point. Check the resulting silhouette, eyes and thin props at native size after reducing to the target grid. Use nearest-neighbor for integer-scale previews and verify real alpha. Report the actual image dimensions and label a large generated still as source art when no native-size sprite was exported.
