"""Validate the timing and declared concurrency of a layered VFX preview."""

import argparse
import json
from pathlib import Path


CUES = ("anticipation", "release", "impact", "recover")
VALUES = {
    "anchor": {"caster", "hand", "weapon", "projectile", "impact", "target"},
    "plane": {"ground", "behind", "front"},
    "blend": {"normal", "additive", "multiply", "screen"},
    "tier": {"core", "standard", "high"},
}


def require(valid, message):
    if not valid:
        raise ValueError(message)


def peak(intervals, tiers):
    changes = {}
    for start, end, count, tier in intervals:
        if tier in tiers:
            delta = changes.setdefault(start, [0, 0])
            delta[0] += 1
            delta[1] += count
            delta = changes.setdefault(end, [0, 0])
            delta[0] -= 1
            delta[1] -= count
    active_layers = active_instances = 0
    peak_layers = peak_instances = 0
    for start in sorted(changes):
        layer_delta, instance_delta = changes[start]
        active_layers += layer_delta
        active_instances += instance_delta
        peak_layers = max(peak_layers, active_layers)
        peak_instances = max(peak_instances, active_instances)
    return {"peak_active_layers": peak_layers, "declared_peak_instances": peak_instances}


def check(manifest):
    require(isinstance(manifest, dict), "Manifest must be an object.")
    duration = manifest.get("durationMs")
    require(type(duration) is int and duration > 0, "durationMs must be a positive integer.")
    events = manifest.get("events")
    require(isinstance(events, dict), "events must be an object.")
    times = [events.get(cue) for cue in CUES]
    require(all(type(t) is int and 0 <= t < duration for t in times),
            "All four cue times must be integers in the preview timeline.")
    require(times == sorted(times), "Cue times are out of order.")
    layers = manifest.get("layers")
    require(isinstance(layers, list) and layers, "layers must be a nonempty list.")
    intervals = []
    ids = set()
    for index, layer in enumerate(layers):
        prefix = f"Layer {index + 1}"
        require(isinstance(layer, dict), f"{prefix} must be an object.")
        key = layer.get("id")
        require(isinstance(key, str) and bool(key) and key not in ids,
                f"{prefix} needs a unique nonempty id.")
        ids.add(key)
        cue = layer.get("cue")
        require(isinstance(cue, str) and cue in CUES, f"{key}: unknown cue.")
        offset, span, count = (layer.get(k) for k in ("offsetMs", "durationMs", "maxInstances"))
        require(type(offset) is int and type(span) is int and span > 0,
                f"{key}: expected integer offset and positive integer duration.")
        require(type(count) is int and count > 0, f"{key}: maxInstances must be positive.")
        for field, allowed in VALUES.items():
            value = layer.get(field)
            require(isinstance(value, str) and value in allowed, f"{key}: unsupported {field}.")
        start = events[cue] + offset
        require(0 <= start < start + span <= duration, f"{key}: window exceeds the preview timeline.")
        intervals.append((start, start + span, count, layer["tier"]))
    require(any(item[3] == "core" for item in intervals), "At least one core layer is required.")
    return {
        "ok": True,
        "layers": len(layers),
        "low": peak(intervals, {"core"}),
        "standard": peak(intervals, {"core", "standard"}),
        "high": peak(intervals, {"core", "standard", "high"}),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.manifest.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as error:
        print(json.dumps({"ok": False, "error": str(error)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
