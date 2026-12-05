# Pose, timing and playback

## Design choices

| Action | Anticipation | Release | Recovery |
| --- | --- | --- | --- |
| Hand seal | Lower center of mass, gather fingers close to chest | Extend one palm with a clear wrist and sleeve | Withdraw the same hand, restore stance |
| Staff cast | Rotate the staff inward and load the rear foot | Point the staff tip along aim | Let sleeve and hair finish after the body settles |
| Blade arc | Lead with the shoulder and pull the weapon away from target | Show a coherent, short arc across the body | Leave the follow-through readable before returning |
| Ground spell | Establish area with a grounded stance | Open the hand or striking pose at the cast point | Keep a stable base until the visible charge ends |

Choose the style that matches the user's design. Treat motion capture or references as pose evidence. For approved character edits, preserve recognizable silhouette, scale, outfit and accessory placement. Inspect special cases such as sheathed weapon continuity, tucked far hands and the transition between idle and cast.

## Shared cue contract

The sample timeline uses `durationMs` for total clip length, `frames` for ordered pose names and hold durations, `events` for the four cues and `anchors` for named points relative to the actor's foot origin. Coordinates are in screen pixels for the right-facing drawing: positive x is right and positive y is down. Use actual project units or convert at import, and flip x for a left-facing drawing. The sample uses `release` for the hand anchor, so the hand position is measured on the release frame.

All timestamps are relative to cast start. Under this sample contract an event coincides with the first millisecond of a frame, including an intentionally held impact or recoil frame. In an engine that supports continuous animation tracks, use exact timeline markers instead of forcing keys at equal intervals. `impact` in the sample is a preview marker for a delayed hit, which gameplay replaces with the actual hit event.

When both skills are installed, check the matching VFX file together with the cast timeline:

```text
python scripts/check_cast.py examples/mua-hoa-cast.json --vfx ../lac-gioi-pixel-vfx/examples/mua-hoa-vfx.json
```

## Runtime review

- Lock facing and aim when requested at cast start. Render the correct mirrored row and the mirrored hand or weapon attachment. A separate movement state should not reverse an active cast or cause an effect to leave the opposite side.
- Trigger on the first crossing of a marker, so variable frame time does not miss it. Ensure that replaying or cancelling an action cannot fire the same release twice. Keep gameplay authority in the engine and preview effects local to the review scene.
- Inspect the sequence at game size with effects off first. Check cuffs, fingers, neckline and the ground anchor. With VFX on, step through the release frame and compare the hand and the emission origin.
- Show both directions in an interactive arena or reproducible clip. Record actual frame counts and whether timing is authored, measured from a reference, or an approximation.
