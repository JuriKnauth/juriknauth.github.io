"""Resize PhotoFlow website images to HD-friendly sizes."""
from __future__ import annotations

from pathlib import Path

from PIL import Image

IMAGES = Path(__file__).resolve().parents[1] / "Images"


def trim_black_void(im: Image.Image, *, threshold: int = 18) -> Image.Image:
    """Crop uniform black margins; keep the full icon art."""
    rgb = im.convert("RGB")
    w, h = rgb.size
    pixels = rgb.load()
    x0, y0, x1, y1 = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            r, g, b = pixels[x, y]
            if r > threshold or g > threshold or b > threshold:
                x0 = min(x0, x)
                y0 = min(y0, y)
                x1 = max(x1, x)
                y1 = max(y1, y)
    if x0 >= x1 or y0 >= y1:
        return rgb
    return rgb.crop((x0, y0, x1 + 1, y1 + 1))


def fit_icon_on_16x9(icon: Image.Image, canvas: tuple[int, int]) -> Image.Image:
    """Scale the whole icon to fit inside 16:9; only outer black is removed."""
    trimmed = trim_black_void(icon)
    cw, ch = canvas
    tw, th = trimmed.size
    scale = min(cw / tw, ch / th)
    nw = max(1, int(round(tw * scale)))
    nh = max(1, int(round(th * scale)))
    scaled = trimmed.resize((nw, nh), Image.Resampling.LANCZOS)
    out = Image.new("RGB", canvas, (0, 0, 0))
    ox = (cw - nw) // 2
    oy = (ch - nh) // 2
    out.paste(scaled, (ox, oy))
    return out


def save_jpg_webp(stem: str, im: Image.Image, *, also_png: bool = False) -> None:
    if also_png:
        im.save(IMAGES / f"{stem}.png")
    im.save(IMAGES / f"{stem}.jpg", quality=88, optimize=True)
    im.save(IMAGES / f"{stem}.webp", quality=85, method=6)
    print(f"{stem}: {im.size[0]}x{im.size[1]}")


def resize_to(im: Image.Image, size: tuple[int, int]) -> Image.Image:
    if im.size == size:
        return im
    return im.resize(size, Image.Resampling.LANCZOS)


def icon_source() -> Image.Image:
    icon_path = IMAGES / "PhotoFlowAppIcon.png"
    if not icon_path.is_file():
        raise SystemExit(f"Missing {icon_path} (copy from PhotoFlow Assets/PhotoFlow.png)")
    return Image.open(icon_path).convert("RGB")


def main() -> None:
    icon = icon_source()
    save_jpg_webp(
        "prePhotoFlowCover",
        fit_icon_on_16x9(icon, (640, 360)),
        also_png=True,
    )
    save_jpg_webp("PhotoFlowCover", fit_icon_on_16x9(icon, (1280, 720)), also_png=True)

    for stem in ("prePhotoFlowTheater", "prePhotoFlowSearch"):
        im = Image.open(IMAGES / f"{stem}.jpg").convert("RGB")
        save_jpg_webp(stem, resize_to(im, (1280, 720)))

    for stem in ("PhotoFlowTheater", "PhotoFlowSearch"):
        im = Image.open(IMAGES / f"{stem}.jpg").convert("RGB")
        save_jpg_webp(stem, resize_to(im, (1920, 1080)))


if __name__ == "__main__":
    main()