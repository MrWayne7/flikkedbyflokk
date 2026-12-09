"""Add new photos to the site.

1. Drop the new photos (JPG/PNG) into photos/full/
2. Run:  python3 scripts/build_photos.py
It creates the web (1600px) and thumb (640px) WebP versions and adds any
new photo to data/photos.json (category "nightlife" by default; edit it there).
"""
import json, pathlib, datetime
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "photos.json"
data = json.loads(DATA.read_text())
known = {p["id"] for p in data["photos"]}
added = 0
for f in sorted((ROOT / "photos" / "full").iterdir()):
    if f.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
        continue
    pid = f.stem
    im = Image.open(f).convert("RGB")
    for folder, size, q in (("web", 1600, 80), ("thumb", 640, 74)):
        out = ROOT / "photos" / folder / f"{pid}.webp"
        if not out.exists():
            c = im.copy(); c.thumbnail((size, size)); c.save(out, "WEBP", quality=q, method=6)
    if pid not in known:
        data["photos"].insert(0, {"id": pid, "title": "Flikked by Flokk", "category": "nightlife",
            "date": datetime.date.today().isoformat(), "w": im.width, "h": im.height,
            "full": f"photos/full/{f.name}", "web": f"photos/web/{pid}.webp",
            "thumb": f"photos/thumb/{pid}.webp", "instagram": ""})
        added += 1
DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False))
print(f"{added} new photo(s) added. Total: {len(data['photos'])}")
