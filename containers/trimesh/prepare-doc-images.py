#!/usr/bin/env python3
from pathlib import Path

from PIL import Image


ROOT = Path("/w")
OUT = ROOT / "results/docs/assets"
MAX_WIDTH = 1200

SOURCES = [
    ROOT / "research/PB-3a.jpg",
    ROOT / "research/PB-3g.jpg",
    ROOT / "research/PB-S5a.jpg",
    *sorted((ROOT / "measurements").glob("*.jpeg")),
    ROOT / "measurements/capture_20261210_133259.jpg",
    ROOT / "results/cad/pb3-pack.png",
    ROOT / "results/cad/pb3-fit-check.png",
    ROOT / "results/diagrams/PB3Architecture.png",
    ROOT / "results/kicad/pb3-replacement-render-iso.png",
]


OUT.mkdir(parents=True, exist_ok=True)
for old in OUT.iterdir():
    if old.is_file():
        old.unlink()
for source in SOURCES:
    target = OUT / source.name
    with Image.open(source) as image:
        image.thumbnail((MAX_WIDTH, MAX_WIDTH), Image.Resampling.LANCZOS)
        if image.mode not in {"RGB", "RGBA"}:
            image = image.convert("RGB")
        if target.suffix.lower() in {".jpg", ".jpeg"}:
            image.convert("RGB").save(
                target,
                format="JPEG",
                quality=72,
                optimize=True,
                progressive=True,
            )
        else:
            image.save(target, format="PNG", optimize=True)
    print(f"{source.name}: {target.stat().st_size} bytes")
