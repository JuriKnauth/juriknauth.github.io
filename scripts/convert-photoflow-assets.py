"""Convert PhotoFlow Images/*.png and new captures to paired .jpg + .webp."""
from __future__ import annotations

from pathlib import Path

from PIL import Image

IMAGES = Path(__file__).resolve().parents[1] / "Images"

# base names without extension; skips if source png missing
BASES = [
    "prePhotoFlowCover",
    "PhotoFlowCover",
    "prePhotoFlowTheater",
    "PhotoFlowTheater",
    "prePhotoFlowMenu",
    "PhotoFlowMenu",
    "prePhotoFlowSearch",
    "PhotoFlowSearch",
    "prePhotoFlowMotion",
    "PhotoFlowMotion",
]


def convert_one(png: Path) -> None:
    img = Image.open(png)
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    stem = png.stem
    img.save(IMAGES / f"{stem}.jpg", quality=90, optimize=True)
    img.save(IMAGES / f"{stem}.webp", quality=85, method=6)


def main() -> None:
    for base in BASES:
        png = IMAGES / f"{base}.png"
        if not png.is_file():
            continue
        convert_one(png)
        print(f"converted {base}")


if __name__ == "__main__":
    main()