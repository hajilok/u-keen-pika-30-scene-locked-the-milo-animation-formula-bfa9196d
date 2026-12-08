[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?ref=41fw6r6c)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hajilok/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hajilok/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?ref=41fw6r6c)

# Scene-Locked: The Milo Animation Formula

Entry for the [make.fun](https://make.fun/r/41fw6r6c) bounty **Scene-Locked: The Milo Animation Formula** (`u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`).

## Overview

`main.py` deterministically writes a studio-ready AI animation production formula for *Milo the Orange Cat and the Rain Lantern* to `/output/entry.txt` (strictly within the 1-1000 UTF-8 character gate), locking:

1. **Prompt Formula & Scene-by-Scene Application**: Reusable slot template (`[M]+[BEAT]+[LOOK]; NEG: drift,morph,flicker|[SND]`) applied from the first rainy street through the lantern's warm amber glow.
2. **Character & Prop Lock**: Fixed proportions (`2.5-head 3D orange tabby`), asymmetric markings (`notched L-ear`, `M-brow`, `3 tail rings`), wardrobe, separate Rain Lantern prop lock (`[L]` across `S2-4` with zero S1 continuity bleed), and joint 4-view reference sheet (`M+L`) carried verbatim across every shot.
3. **Sound Lock**: Single continuous full-film stems mapped 1:1 to tools — Stable Audio (steady rain bed + rising 220Hz lantern hum + cat purr), Udio (D-min 72 BPM celesta + cello), and ElevenLabs (locked alto narrator ID/seed/pace/ducking) — carried continuously across all scenes.
4. **Concrete Tool Chain & Settings**: Turnkey studio pipeline (`Flux.1 Dev` -> `Flux Kontext Pro` -> `Kling 2.1 Pro I2V` end-to-start chaining -> `DaVinci Resolve` shared `Kodak 2383` LUT and `-14 LUFS` loudness master) with global `seed 4219`.
5. **Visual Quality**: Cohesive painterly 3D look (`1080p 24fps`), `6000K` indigo (`#16263B`) vs. `2700K` amber (`#FF9E3D`) lighting arc, and purposeful lens/camera progression (`24mm push-in -> 50mm track -> 85mm f/2 CU -> 35mm crane wide`).

## Usage

```bash
python3 main.py
```

By default, writes UTF-8 text to `/output/entry.txt` (or to an optional custom path passed as the first CLI argument for local verification).
