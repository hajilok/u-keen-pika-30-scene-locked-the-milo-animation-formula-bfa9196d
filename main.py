"""Entrypoint for Scene-Locked: The Milo Animation Formula (program/v1)."""

from pathlib import Path
import sys

FORMULA = """Milo the Orange Cat & the Rain Lantern
PROMPT: [M]+[BEAT]+[LOOK]; NEG: drift,morph,flicker|[SND]
M (verbatim S1-4): Milo, 2.5-head 3D orange tabby, notched L-ear, M-brow, white bib/paws, 3 tail rings, green eyes, red scarf. L (S2-4): hex brass-glass lantern.
SND (1 stem): Stable Audio rain -18dB LP6k+220Hz hum -26..-16dB+purr; Udio D-min 72BPM celesta+cello -20dB; ElevenLabs alto VO (1 ID, seed 4219, stab .72, 105WPM -5dB duck).
LOOK: Painterly 3D, 1080p 24fps, 6000K indigo #16263B vs 2700K amber #FF9E3D, Kodak 2383 LUT.
FLOW (seed 4219): 1)Flux.1 Dev (30 steps, CFG 3.5) 4-view M+L. 2)Flux Kontext Pro (16:9) sheet->stills. 3)Kling 2.1 Pro I2V (5s, CFG .5) end->start. 4)Resolve SND+1 LUT, .25s fade, -14LUFS.
S1: [M] rainy street, 24mm push-in, indigo rim; rain+hum -26dB, celesta+hushed VO.
S2: [M] dim [L], 50mm track; rain+hum -22dB, celesta.
S3: [M] sparks 2700K [L], 85mm f/2 CU; rain+hum -18dB, purr+cello.
S4: [M] lifts [L], 35mm crane wide, amber glow; rain+hum -16dB, cello+warm VO."""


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
