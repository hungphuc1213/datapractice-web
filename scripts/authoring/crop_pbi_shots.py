# scripts/authoring/crop_pbi_shots.py
"""Crop the raw Power BI Desktop / Power Query screenshots (build/pbi-screens/raw, taken from the project written by
gen_pbi_screens.py) into the course pictures apps/web/public/pbi/<name>.webp. The window title bar is always cut off:
it shows the signed-in account.

    python scripts/authoring/crop_pbi_shots.py
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
RAW, OUT = ROOT / "build/pbi-screens/raw", ROOT / "apps/web/public/pbi"
MAX_W = 1500


def s(x0: float, y0: float, x1: float, y1: float) -> tuple[int, int, int, int]:
    """Box in 1456-wide screen coordinates -> pixels of the raw capture."""
    k = 1920 / 1456
    return round(x0 * k + 11), round(y0 * k + 11), round(x1 * k + 11), round(y1 * k + 11)


WINDOW = s(0, 29, 1456, 764)
GRID = s(240, 192, 1216, 765)
TOP = s(0, 29, 1456, 500)
PQ = {
    "pq-editor": ("155052", s(0, 0, 1456, 765)),
    "pq-status": ("155215", s(240, 192, 840, 470)),
    "pq-duplicates": ("155210", s(240, 192, 1216, 600)),
    "pq-missing": ("155208", s(240, 192, 1456, 765)),
    "pq-customers": ("155226", s(240, 192, 1216, 600)),
    "pq-quality": ("155325", s(240, 192, 1216, 765)),
    "pq-types": ("155252", s(240, 192, 1216, 640)),
    "pq-format": ("155345", TOP),
    "pq-split-menu": ("155349", TOP),
    "pq-split": ("155358", s(470, 240, 960, 550)),
    "pq-replace": ("155408", s(470, 215, 985, 575)),
    "pq-conditional": ("155459", s(145, 165, 1312, 625)),
    "pq-products": ("155111", s(240, 192, 1216, 600)),
    "pq-remove-rows": ("155522", TOP),
    "pq-transform": ("155337", TOP),
    "pq-add-column": ("155416", TOP),
    "pq-merge": ("155602", s(345, 55, 1112, 735)),
    "pq-join-kinds": ("155613", s(345, 55, 1112, 735)),
    "pq-nested": ("155221", s(240, 192, 1000, 625)),
    "pq-append": ("155144", s(240, 192, 1456, 765)),
    "pq-one-per-customer": ("155301", s(240, 192, 1456, 537)),
    "pq-error": ("155151", s(0, 190, 1456, 765)),
}
MAIN = {
    "get-data": ("main/155631", s(0, 40, 760, 750)),
    "relationship": ("main/155714", s(75, 215, 690, 600)),
    "model": ("main/155710", s(25, 185, 1062, 688)),
    "model-window": ("model", (11, 66, 1931, 1019)),
    "table-date": ("table-date", (11, 66, 1931, 1019)),
    "table-fact": ("table-fact", (11, 66, 1931, 1019)),
    "dax-measure": ("dax-measure", (11, 66, 1931, 760)),
    "dax-column": ("dax-column", (11, 66, 1931, 760)),
    "edit-interactions": ("interactions", (11, 66, 1605, 935)),
    "report-window": ("p33", (11, 66, 1931, 1019)),
    "visual-window": ("v1/p1", (11, 66, 1931, 1019)),
}
PAGES = [*map(str, range(110, 132)), "same-total", "months", "size-slicer", "all-regions", "ly-blank", "line", "pie-bar",
         "slicers", "", "cross-filter", "dashboard", "aov", "kpi-bottom"]
CANVAS = (116, 264, 1264, 925)


def unframe(page: Image.Image) -> Image.Image:
    """Paint out the frame, handles and floating buttons of a selected visual."""
    grey = page.convert("L").point(lambda v: 1 if v < 225 else 0)
    cols = [sum(grey.crop((x, 0, x + 1, page.height)).tobytes()) for x in range(page.width)]
    rows = [sum(grey.crop((0, y, page.width, y + 1)).tobytes()) for y in range(page.height)]
    lines = [x for x, n in enumerate(cols) if n > page.height * 0.6]
    if len(lines) < 2 or lines[-1] - lines[0] < 150:
        return page
    x0, x1 = lines[0], lines[-1]
    flat = [y for y, n in enumerate(rows) if n > (x1 - x0) * 0.85]
    if len(flat) < 2:
        return page
    y0, y1 = flat[0], flat[-1]
    draw = ImageDraw.Draw(page)
    for box in ((x0 - 11, 0, x0 + 11, page.height), (x1 - 11, 0, page.width, page.height), (x0, 0, x1, y0 + 11),
                (x0, y1 - 11, x1, page.height), (x1 - 130, 0, x1, y0 + 26)):
        draw.rectangle(box, fill="white")
    return page


def ink(im: Image.Image) -> Image.Image:
    """Report canvas trimmed to its visuals (selection frame and handles are light grey and do not count)."""
    page = unframe(im.crop(CANVAS))
    r, g, b = page.split()
    sat = Image.eval(Image.merge("RGB", (r, g, b)).convert("HSV").split()[1], lambda v: 255 if v > 90 else 0)
    dark = page.convert("L").point(lambda v: 255 if v < 110 else 0)
    boxes = [m.getbbox() for m in (sat, dark) if m.getbbox()]
    x0, y0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
    x1, y1 = max(b[2] for b in boxes), max(b[3] for b in boxes)
    return page.crop((max(0, x0 - 24), max(0, y0 - 20), min(page.width, x1 + 24), min(page.height, y1 + 20)))


def numbered(im: Image.Image, points: list[tuple[int, int]]) -> Image.Image:
    draw = ImageDraw.Draw(im)
    font = ImageFont.load_default(24)
    for n, (x, y) in enumerate(points, 1):
        draw.ellipse((x - 18, y - 18, x + 18, y + 18), fill="#974c86", outline="white", width=3)
        draw.text((x, y), str(n), fill="white", font=font, anchor="mm")
    return im


def save(name: str, im: Image.Image) -> None:
    if im.width > MAX_W:
        im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
    im.save(OUT / f"{name}.webp", quality=82, method=6)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (src, box) in {**{k: (f"pq/{f}", b) for k, (f, b) in PQ.items()}, **MAIN}.items():
        save(name, Image.open(RAW / f"{src}.png").convert("RGB").crop(box))
    for i, page in enumerate(PAGES, 1):
        if not page:  # p31 is taken as edit-interactions
            continue
        src = RAW / f"p{i}.png" if (RAW / f"p{i}.png").exists() else RAW / f"v1/p{i}.png"
        save(f"visual-{page}" if page.isdigit() else page, ink(Image.open(src).convert("RGB")))
    # Two tables keep a little of the selection frame: cut / paint it.
    save("visual-125", Image.open(OUT / "visual-125.webp").crop((0, 16, 520, 625)))
    im = Image.open(OUT / "visual-128.webp")
    draw = ImageDraw.Draw(im)
    draw.rectangle((372, 0, 440, 130), fill="white")
    draw.rectangle((440, 0, im.width, 34), fill="white")
    save("visual-128", im)
    save("report-numbered", numbered(Image.open(OUT / "report-window.webp"),
                                     [(60, 214), (1481, 128), (1380, 168), (1170, 168), (640, 128)]))
    files = list(OUT.glob("*.webp"))
    print(len(files), "pictures,", sum(f.stat().st_size for f in files) // 1024, "KB")


if __name__ == "__main__":
    main()
