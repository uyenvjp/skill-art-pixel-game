# Animation and review

## Layer the actions

- Give body motion, blink, steps and accessories separate clocks when the user wants them to keep moving at the same time. Blink changes the eyes of the current frame. It must not pause or restart hair or cloth. Check the frames immediately before and after the blink as well as the idle loop seam.
- Keep the feet on the same baseline unless the action calls for a lift. For characters that keep the idle upper-body rhythm while moving, drive the foot cycle by actual distance traveled. Ease any running lift back to the baseline on stopping. If the character is blocked, stop the gait instead of running in place.
- Build secondary movement from the established art. Loose ends can trail the character's lift by a fraction of a step. Separate bangs or locks may move at different phases while roots, flowers and eyes stay registered. Cloth sways without changing its cut, colors or accessories. At native size, check for stray edges, exposed seams and disappearing details.
- For left/right casting, lock facing to the aim chosen at the start of the cast. Use the same facing for the sprite, extended arm and effect origin. If the target is fixed at cast start, movement input and later cursor movement must not change it. Time effect release to the pose with the hand extended.

## Match and compare

- When given an approved motion source, map frames and actions by source index. Mark an intentional exception, such as replacing a meditation frame with a standing recovery. Preserve the source timing only when actual timing data is available.
- Measure a specific feature relevant to the user's feedback, such as head lift, foot baseline or arm reach. Use the same coordinate system and scale on both characters. For a pixel proxy, record the region and color rule rather than calling it an exact joint estimate. Record any remaining mismatch.
- Use a numbered contact sheet plus play/pause, speed and frame stepping for visual review. For an interactive comparison, give both sprites the same test map scale, input, aim and time base. Mark generic test effects and guessed timing separately from the artwork.
- Inspect all affected clips and seams. Pay particular attention to shoulder–cuff–hand continuity, same-outfit silhouette, blink transitions, both facings and the point where feet return to the floor.

## File audit

Use the included script when exporting a directory of individual PNG frames. It requires Python 3 and Pillow. It checks count, cell dimensions, alpha, edge clearance and the number of distinct visible drawings.

```text
python scripts/verify_frames.py path/to/frames --glob "pose-[0-9]*.png" --count 41 --cell 232x232
```

Choose the actual frame pattern, count and dimensions for the project. Omit optional values when there is no requirement. The script does not validate anatomy, action order, timing or resemblance to a reference.
