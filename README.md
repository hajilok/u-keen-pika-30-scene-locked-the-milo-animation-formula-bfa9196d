[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?ref=41fw6r6c)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hajilok/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hajilok/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?ref=41fw6r6c)

# Scene-Locked: The Milo Animation Formula

Entry for the [make.fun](https://make.fun/r/41fw6r6c) bounty **Scene-Locked: The Milo Animation Formula** (`u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`).

## Overview

`main.py` deterministically writes a studio-ready AI animation production formula for *Milo the Orange Cat and the Rain Lantern* to `/output/entry.txt` (strictly within the 1-1000 UTF-8 character gate), locking:

1. **Two-Stage Prompt Formula & Scene-by-Scene Application**: Separates still keyframe generation (`STILL: MILO+[BEAT]+LOOK --oref sheet --ow 250 --sref look --sw 80`) from video interpolation (`I2V: start+end+[MOVE],rain`) with targeted negatives (`Neg: fur/size drift,flicker`), applied with concrete action verbs from the rainy street to the lantern's amber glow.
2. **Character & Prop Lock**: Fixed proportions (`2.5-head 3D orange tabby`), asymmetric markings (`notched left ear`, `M-stripe`, `white bib/paws`, `3 tail rings`, `green eyes`, `red scarf`) carried verbatim across `S1-4`, paired with Midjourney v7 Omni Reference (`--oref sheet --ow 250`) and a separate `S2-4` `hex brass lantern` prop lock preventing S1 bleed.
3. **Sound Lock (4 Continuous Stems, Mute I2V)**: Explicitly mutes native clip audio and locks 4 continuous stems mapped 1:1 to tools — `Stable Audio 2.5` (rain `-18dB LP6k`, rising `220Hz` hum `-28..-16dB`, cat purr), `Udio` (`D-min 72BPM celesta/cello -20dB`), and `ElevenLabs` (`alto VO`, `1 ID`, `stab .72`, request-`stitched`, `-6dB duck`) — carried continuously through every scene.
4. **Concrete Tool Chain & Settings**: Zero-guesswork native `1080p 24fps` pipeline (`Midjourney v7 (seed 4219)` 4-view sheet + look -> `16:9 start+end` keyframes -> `Kling 2.1 (image+image_tail, 5s, cfg .5)` -> `DaVinci Resolve` `1 LUT`, `.3s fade`, `-14LUFS`).
5. **Visual Quality**: Cohesive painterly 3D look (`1080p 24fps`), `6000K` indigo (`#16263B`) vs. `2700K` amber (`#FF9E3D`) palette under `Kodak 2383 LUT`, lighting cues in every scene (`indigo -> glint -> 2700K -> amber`), and cinematic lens arc (`24mm push -> 50mm track -> 85mm f/2 CU -> 35mm crane`).

## Usage

```bash
python3 main.py
```

By default, writes UTF-8 text to `/output/entry.txt` (or to an optional custom path passed as the first CLI argument for local verification).
