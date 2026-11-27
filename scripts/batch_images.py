# /// script
# requires-python = ">=3.12"
# dependencies = ["pillow"]
# ///
from pathlib import Path

from PIL import Image, ImageOps

SRC_DIR = Path("raw_photos")
OUT_DIR = Path("web_ready_photos")
MAX_SIZE = (1200, 1200)
PHOTO_TYPES = {".jpg", ".jpeg", ".png", ".webp"}


def flatten(im: Image.Image) -> Image.Image:
    # JPEG has no transparency: put see-through PNGs on white
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        white = Image.new("RGB", im.size, "white")
        white.paste(im, mask=im.getchannel("A"))
        return white
    return im.convert("RGB")


def process_images(src_dir: Path, out_dir: Path) -> int:
    out_dir.mkdir(exist_ok=True)
    count = 0
    for path in sorted(src_dir.iterdir()):
        if path.suffix.lower() not in PHOTO_TYPES:
            continue
        with Image.open(path) as im:
            im = flatten(ImageOps.exif_transpose(im))
            im.thumbnail(MAX_SIZE, Image.Resampling.LANCZOS)
            # keep the old extension so a.png and a.jpg
            # do not overwrite each other
            name = f"{path.stem}_{path.suffix[1:].lower()}.jpg"
            im.save(out_dir / name, "JPEG",
                    quality=85, optimize=True)
            count += 1
    return count


if __name__ == "__main__":
    total = process_images(SRC_DIR, OUT_DIR)
    print(f"Optimized {total} images into {OUT_DIR}")
