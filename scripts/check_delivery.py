"""Read-only export checks. Requires Pillow."""
import argparse
import hashlib
from pathlib import Path
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument("folder", type=Path)
p.add_argument("--count", type=int, required=True)
p.add_argument("--long-edge", type=int, required=True)
a = p.parse_args()
files = sorted(f for f in a.folder.iterdir() if f.is_file() and f.suffix.lower() in {".png",".jpg",".jpeg",".tif",".tiff",".webp"})
seen = {}
bad = len(files) != a.count or not files
print("Found", len(files), "expected", a.count)
for f in files:
    try:
        with Image.open(f) as im:
            im.load()
            size = im.size
        key = hashlib.sha256(f.read_bytes()).hexdigest()
        issues = []
        if max(size) != a.long_edge:
            issues.append("wrong long edge")
        if key in seen:
            issues.append("duplicate of " + seen[key])
        seen[key] = f.name
        print(f.name, size, issues or "OK")
        bad |= bool(issues)
    except Exception as e:
        print(f.name, str(e))
        bad = True
raise SystemExit(int(bad))
