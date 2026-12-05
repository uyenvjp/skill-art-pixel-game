---
name: lac-gioi-cast-motion
description: Create full-body Lạc Giới casting and attack animations. Use for pose timing, hands, weapons, mirrored directions, release cues and recovery.
---

# Lạc Giới cast motion

Build an animation with a clear intention and contact moment. Start from the approved master for that character and the actual game camera. Use the same face, neck, proportions, costume, weapon and foot anchor across poses. Read [Pose and playback](references/pose-and-playback.md) for construction and verification. The [Mưa hoa sample](examples/mua-hoa-cast.json) pairs with the VFX skill's example.

## Choreograph the pose

1. Define what the character does with the hand or weapon. Draft distinct ready, anticipation, release, impact or recoil, and recovery poses. For each key pose, specify which shoulder leads, where the visible wrist goes, what the other arm does and which foot carries weight. Use whole-body sprites with a clean silhouette. Keep a hand connected from shoulder through sleeve and cuff.
2. Give the action an intentional rhythm. Let preparation establish the direction, make release readable at game size and give recovery enough time to return to a valid loop or standing pose. Add in-betweens where the body or silhouette jumps. Vary frame holds by action instead of treating frame count as speed.
3. Keep secondary motion distinct. Hair tips, cuffs and hems may follow the gesture with a small delay. Lock garment identity across frames and keep a continuous neck and shoulder. Blink is a facial layer when needed. It should not restart an animation or replace a key release expression.
4. Export one-shot clips with frame durations and the shared `anticipation`, `release`, `impact` and `recover` cues. Position the hand or weapon anchor at the actual visual origin. If the attack has a projectile or delayed hit, the gameplay impact supplies the real timing and location.

## Validate in motion

Preview the body on its own, then add VFX using the same cue times. Test left and right, release while moving, two quick casts and cancellation. Hold aim for the action, unless the design explicitly calls for retargeting. Confirm that only one cast fires per execution.

Deliver the numbered poses, the playable preview and the cue map. Compare scope, geometry and timing separately when asked to match another animation. Use `python scripts/check_cast.py examples/mua-hoa-cast.json` for a timeline check. This verifies frame timing and anchors as data. Visually inspect the actual art before accepting it.
