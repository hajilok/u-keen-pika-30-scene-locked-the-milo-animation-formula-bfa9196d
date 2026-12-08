"""Entrypoint for Scene-Locked: The Milo Animation Formula (program/v1)."""

from pathlib import Path
import sys

FORMULA = """Milo the Orange Cat & the Rain Lantern - Formula
PROMPT: [C]+[BEAT]+[LOOK] --no drift,extra limbs,flicker | [A]
C (verbatim S1-S4): Milo, 1:2.5 3D orange tabby, notched L-ear, M-brow, white bib/paws, 3 tail rings, green eyes, red scarf, brass Rain Lantern.
A (1 unbroken stem): Stable Audio rain -18dB (LP 6kHz) + 220Hz hum (-26 to -16dB); Udio D-min 72BPM celesta+cello -20dB; ElevenLabs alto VO (seed 4219, stab 0.72, 105WPM, -5dB duck), purr.
LOOK: Painterly 3D, 1080p 24fps, 6000K indigo vs 2700K amber key, Kodak 2383 LUT.
STEPS: 1)Flux.1 (seed 4219, 30 steps, CFG 3.5) 4-view sheet. 2)IP-Adapter 0.85 keyframes. 3)Kling 2.1 I2V (5s, CFG 0.5, motion 0.45) last->start. 4)Resolve 1 LUT, 6f fades, -14LUFS.
S1 Street: [C] wet cobbles, 24mm push-in | [A] rain, hum -26dB, VO.
S2 Find: [C] dim lantern, 50mm track | [A] rain, hum -22dB.
S3 Spark: [C] 2700K ember, 85mm f/2 CU | [A] rain, hum -18dB, purr.
S4 Glow: [C] lit alley, 35mm crane wide | [A] rain, hum -16dB, cello+VO."""


def validate_formula(text: str) -> str:
    """Validate pure UTF-8 text and strict 1..1000 character gate."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Formula must not be empty or whitespace-only.")
    if len(cleaned) > 1000:
        raise ValueError(f"Formula exceeds 1000-char gate: {len(cleaned)} chars.")
    return cleaned


def main() -> None:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = validate_formula(FORMULA)
    out_path.write_text(payload, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
