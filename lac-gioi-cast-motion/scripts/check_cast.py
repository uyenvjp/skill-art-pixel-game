"""Validate a cast frame timeline and optionally check its VFX event alignment."""

import argparse
import json
from pathlib import Path


CUES = ("anticipation", "release", "impact", "recover")


def require(valid, message):
    if not valid:
        raise ValueError(message)


def check(clip, vfx=None):
    require(isinstance(clip, dict), "Clip must be an object.")
    frames = clip.get("frames")
    require(isinstance(frames, list) and frames, "frames must be a nonempty list.")
    starts = {}
    clock = 0
    for index, frame in enumerate(frames):
        require(isinstance(frame, dict), f"Frame {index} must be an object.")
        pose = frame.get("pose")
        hold = frame.get("durationMs")
        require(isinstance(pose, str) and bool(pose.strip()), f"Frame {index} needs a pose name.")
        require(type(hold) is int and hold > 0, f"Frame {index} needs a positive integer durationMs.")
        starts[clock] = {"frame": index, "pose": pose}
        clock += hold
    duration = clip.get("durationMs")
    require(type(duration) is int and duration == clock, "durationMs differs from the frame total.")
    events = clip.get("events")
    require(isinstance(events, dict), "events must be an object.")
    times = [events.get(cue) for cue in CUES]
    require(all(type(t) is int and t in starts for t in times),
            "All four cues must start on existing frames.")
    require(times == sorted(times), "Cue times are out of order.")
    anchors = clip.get("anchors")
    require(isinstance(anchors, dict), "anchors must be an object.")
    for event, anchor in anchors.items():
        require(event in events and isinstance(anchor, dict), f"{event}: invalid event anchor.")
        name = anchor.get("name")
        require(isinstance(name, str) and bool(name.strip()), f"{event}: missing anchor name.")
        require(all(type(anchor.get(axis)) is int for axis in ("x", "y")),
                f"{event}: x and y must be integer screen coordinates.")
    require("release" in anchors, "Expected a release anchor.")
    if vfx is not None:
        require(isinstance(vfx, dict) and isinstance(vfx.get("events"), dict),
                "VFX manifest needs an events object.")
        for cue in CUES:
            time = vfx["events"].get(cue)
            require(type(time) is int and events[cue] == time, f"VFX cue differs: {cue}.")
    return {
        "ok": True,
        "frames": len(frames),
        "durationMs": clock,
        "cueFrames": {cue: starts[events[cue]] for cue in CUES},
        "releaseAnchor": anchors["release"],
        "vfxSynced": vfx is not None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip", type=Path)
    parser.add_argument("--vfx", type=Path)
    args = parser.parse_args()
    try:
        clip = json.loads(args.clip.read_text(encoding="utf-8-sig"))
        vfx = json.loads(args.vfx.read_text(encoding="utf-8-sig")) if args.vfx else None
        print(json.dumps(check(clip, vfx), indent=2))
    except (OSError, ValueError) as error:
        print(json.dumps({"ok": False, "error": str(error)}, ensure_ascii=False))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
