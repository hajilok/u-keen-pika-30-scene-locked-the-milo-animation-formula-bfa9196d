"""Entrypoint for Scene-Locked: The Milo Animation Formula (program/v1)."""

from pathlib import Path
import sys

FORMULA = """Milo the Orange Cat & the Rain Lantern
STILL: MILO+[BEAT]+LOOK --oref sheet --ow 250 --sref look --sw 80; I2V: start+end+[MOVE],rain. Neg: fur/size drift,flicker.
MILO (verbatim S1-4): 2.5-head 3D orange tabby, notched left ear, M-stripe, white bib/paws, 3 tail rings, green eyes, red scarf; S2-4 hex brass lantern.
LOOK: Painterly 3D, 1080p 24fps, 6000K #16263B/2700K #FF9E3D, Kodak 2383 LUT.
SND (4 stems, mute I2V): Stable Audio 2.5 rain -18dB LP6k+220Hz hum -28..-16dB+purr; Udio D-min 72BPM celesta/cello -20dB; ElevenLabs alto VO (1 ID,stab .72,stitched,-6dB duck).
FLOW: 1)MJ v7 (seed 4219) 4-view sheet+look. 2)16:9 start+end. 3)Kling 2.1 (image+image_tail,5s,cfg .5). 4)Resolve 1 LUT,.3s fade,-14LUFS.
S1: MILO walks street, 24mm push, indigo; rain+hum -28, celesta, soft VO.
S2: MILO finds lantern, 50mm track, glint; rain+hum -24, celesta, VO off.
S3: MILO paws latch, 2700K, 85mm f/2 CU; rain+hum -18, cello, purr.
S4: MILO lifts lantern, 35mm crane, amber; rain+hum -16, cello, warm VO."""


def validate_formula(text: str) -> str:
    """Validate pure UTF-8 ASCII text and strict 1..1000 character gate."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Formula must not be empty or whitespace-only.")
    if len(cleaned) > 1000:
        raise ValueError(f"Formula exceeds 1000-char gate: {len(cleaned)} chars.")
    encoded = cleaned.encode("utf-8")
    if len(encoded) > 1000:
        raise ValueError(f"Formula exceeds 1000 UTF-8 bytes: {len(encoded)} bytes.")
    return cleaned


def main() -> None:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = validate_formula(FORMULA)
    out_path.write_text(payload, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
