"""Cut the 4x4 pig sprite sheet and assemble an animated GIF.

Input:  assets/sprite_sheet.jpg (1254x1254, 4 rows x 4 cols)
Output: assets/sprites/pig_XX.png (16 frames), assets/pig_animation.gif
"""

from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SHEET = ROOT / "assets" / "sprite_sheet.jpg"
SPRITE_DIR = ROOT / "assets" / "sprites"
GIF_PATH = ROOT / "assets" / "pig_animation.gif"

ROWS, COLS = 4, 4
FRAME_SIZE = 256           # final square size of every frame
FRAME_MS = 140             # per-frame delay in the GIF
BG_THRESHOLD = 238         # pixels brighter than this become transparent
PAD = 6                    # padding around the trimmed sprite


def trim_background(tile: Image.Image) -> Image.Image:
    """Crop the near-white border so every sprite fills its frame consistently."""
    rgb = tile.convert("RGB")
    px = rgb.load()
    w, h = rgb.size
    left, top, right, bottom = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if r < BG_THRESHOLD or g < BG_THRESHOLD or b < BG_THRESHOLD:
                if x < left:
                    left = x
                if x > right:
                    right = x
                if y < top:
                    top = y
                if y > bottom:
                    bottom = y
    if right < left or bottom < top:
        return tile
    left = max(0, left - PAD)
    top = max(0, top - PAD)
    right = min(w, right + PAD + 1)
    bottom = min(h, bottom + PAD + 1)
    return tile.crop((left, top, right, bottom))


def fit_square(img: Image.Image, size: int, bg=(255, 255, 255)) -> Image.Image:
    """Letterbox the sprite into a square canvas of `size` px."""
    w, h = img.size
    scale = min(size / w, size / h)
    new_w, new_h = max(1, int(w * scale)), max(1, int(h * scale))
    resized = img.resize((new_w, new_h), Image.LANCZOS)
    canvas = Image.new("RGB", (size, size), bg)
    canvas.paste(resized, ((size - new_w) // 2, (size - new_h) // 2))
    return canvas


def main() -> None:
    SPRITE_DIR.mkdir(parents=True, exist_ok=True)
    sheet = Image.open(SHEET).convert("RGB")
    W, H = sheet.size
    cell_w, cell_h = W // COLS, H // ROWS

    frames = []
    for row in range(ROWS):
        for col in range(COLS):
            box = (col * cell_w, row * cell_h, (col + 1) * cell_w, (row + 1) * cell_h)
            tile = sheet.crop(box)
            trimmed = trim_background(tile)
            frame = fit_square(trimmed, FRAME_SIZE)
            index = row * COLS + col
            frame.save(SPRITE_DIR / f"pig_{index:02d}.png")
            frames.append(frame)

    frames[0].save(
        GIF_PATH,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_MS,
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(f"Wrote {len(frames)} frames -> {SPRITE_DIR}")
    print(f"Wrote animated GIF -> {GIF_PATH}")


if __name__ == "__main__":
    main()
