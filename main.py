#!/usr/bin/env python3
"""Milo Animation Formula v2 (second pass) — Scene-Lock Sheet.

Writes the replacement entry for the make.fun bounty
"Scene-Locked: The Milo Animation Formula" to entry.txt.

The entry is a production lock sheet, not a prose template: every
character, sound and camera value is a number, locked scene by
scene, with a drift check at the end. Standard library only.
"""

import hashlib
import os
import sys

ENTRY = (
    "MILO SCENE-LOCK SHEET \u2014 7 scenes, 42 locks.\n"
    "CHAR (same words every scene): orange tabby, head:body 1:1.4, "
    "amber eyes, white chest, notch left ear, white tail tip.\n"
    "SOUND (fixed): rain 38dB, lantern hum 220Hz, music-box 72BPM, "
    "purr 25Hz only.\n"
    "TEMPLATE: '[CHAR] in [PLACE], [ACTION], rain 38dB, hum 220Hz, "
    "[LIGHT] [CAM].'\n"
    "TOOLS: Midjourney v6 --ar 16:9 seed 4177 > Runway Gen-4 24fps 5s, "
    "motion 3 > DaVinci LUT 'LanternWarm' > Audition rain -18dB, "
    "hum -24dB.\n"
    "S1 ALLEY: CHAR under awning, neon, 5600K, 35mm low. "
    "S2 STREET: CHAR chases paper boat, puddles, sodium, tracking 50mm. "
    "S3 BRIDGE: CHAR meets seller, hum swells, 3200K, dolly-in. "
    "S4 MARKET: CHAR weaves stalls, steam, canvas, handheld 35mm. "
    "S5 ROOF: CHAR climbs wet tiles, city glow, crane up. "
    "S6 LANTERN ROOM: CHAR lights lantern, GLOW 100, hum peaks, 2800K, "
    "close-up 85mm. S7 DAWN: CHAR asleep by lantern, rain stops, hum 0, "
    "24mm pull-back.\n"
    "VERIFY: re-render scenes off by >1 value; 7 scenes, 42 locks, "
    "max 1 re-render \u2014 never the whole film."
)

MAX_CHARS = 1000

# The form must stay full: every section header and every scene marker.
REQUIRED_SECTIONS = ("CHAR", "SOUND", "TEMPLATE", "TOOLS", "VERIFY")
REQUIRED_SCENES = ("S1 ", "S2 ", "S3 ", "S4 ", "S5 ", "S6 ", "S7 ")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back verification: the gate requires 1-1000 UTF-8 characters.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(back) <= MAX_CHARS:
        print(f"length {len(back)} outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    missing = [s for s in REQUIRED_SECTIONS if s not in back]
    missing += [s for s in REQUIRED_SCENES if s not in back]
    if missing:
        print(f"incomplete form, missing: {missing}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(back.encode("utf-8")).hexdigest()
    print(f"wrote {path}: {len(back)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
