# Layer playbook

## A rich effect without a single flat glow

Think in depth planes and time. Give the effect a recognizable silhouette even with the small details disabled.

| Plane | Layer ideas | Function |
| --- | --- | --- |
| Under the actor | Planar ring, broken rune marks, ground shadow or dust, contact decals | Set scale, area and depth |
| Behind the actor | Wind ribbons, orbiting petals, delayed outline arc, secondary trail | Add motion around the silhouette |
| At the attack | Hand charge, weapon glint, main arc or projectile, bright edge, compact colored core | Carry the direction and action |
| At contact | Tight flash, shock ring, outward fragments, surface dust | Confirm where and when it hits |
| After contact | Dropping embers, fading petal streaks, final decal | Resolve the motion |

Start with a readable core, then add accents around it. For a showpiece, 12–18 distinct layers can work when spread across the phases. Peak together selectively. A moving cutoff, a staggered petal burst and a quiet final accent often read more clearly than a screen full of equally bright layers. Let particles travel along arcs and drift after impact, using coherent pixel clusters rather than noise.

Use one main hue family, a brighter core and controlled contrasting accents. Favor hard alpha for pixel pieces and use low-opacity additive light only where it supports the silhouette. Subtle depth cues belong behind the character. Short flashes belong at release or contact and should not obscure the user’s moving targets.

## Cue contract

The manifest's `events` object records `anticipation`, `release`, `impact` and `recover` in milliseconds relative to cast start. The cast animation owns the release pose and its attachment point. In gameplay, hit, position and area come from the game event. When binding a visual event, use a hand, weapon tip, caster position, projectile or actual impact anchor as appropriate.

Each layer has an `id`, `cue`, signed `offsetMs`, positive `durationMs`, `anchor`, `plane`, `blend`, `tier` and `maxInstances`. The active window is half-open. Put windup information on the floor or near the caster. Core action layers should survive quality reduction. Disable decorative fragments, wisps and additive overdraw first.

Use a fixed preview seed for comparisons. Pool particle emitters when the engine supports it. Profile actual frame time, draw submissions and overdraw on intended hardware if the effect is costly. Layer count alone does not predict cost.
