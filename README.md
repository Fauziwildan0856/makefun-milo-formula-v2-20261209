# Milo Scene-Lock Sheet — make.fun entry

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Fauziwildan0856/makefun-milo-formula-v2-20261209/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Fauziwildan0856/makefun-milo-formula-v2-20261209/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A second-pass entry for the make.fun bounty **"Scene-Locked: The Milo Animation Formula"** — a production lock sheet for AI animation video of Milo the Orange Cat and the Rain Lantern.

Instead of a prose template, the entry is a **Scene-Lock Sheet**: every character, sound and camera value is a number, locked scene by scene across 7 scenes (42 locks), with a drift check at the end. A stranger can run it without asking a question: copy the CHAR block verbatim into every scene, keep the rain at 38dB and the lantern hum at 220Hz, follow the Midjourney → Runway → DaVinci → Audition chain, and re-render only the scenes that drift by more than one value.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

`main.py` (Python standard library only) writes the entry to `entry.txt` in the output directory, then reads it back and verifies it is 1–1000 UTF-8 characters.

## Files

- `main.py` — the entry program (stdlib only).
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim.
