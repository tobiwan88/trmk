"""Convert blog source images in img/ to resized WebP in img/web/ (originals untouched)."""
import re
import sys
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'img'
DST = SRC / 'web'
MAX_WIDTH = 1600
QUALITY = 80


def slugify(stem):
    return re.sub(r'[^a-z0-9]+', '-', stem.lower()).strip('-')


AFK_SRC = ROOT / 'pictures' / 'me'
AFK_DST = AFK_SRC / 'afk'
AFK_NAMES = ('climb', 'glacier', 'timmelsjoch', 'pizza')
AFK_WIDTH = 1200


def optimize_afk():
    """Homepage "Away from the keyboard" prints: pictures/me/<name>.webp -> pictures/me/afk/<name>.webp."""
    AFK_DST.mkdir(exist_ok=True)
    for name in AFK_NAMES:
        src = AFK_SRC / f'{name}.webp'
        out = AFK_DST / src.name
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            if im.width > AFK_WIDTH:
                im = im.resize((AFK_WIDTH, round(im.height * AFK_WIDTH / im.width)), Image.LANCZOS)
            im.save(out, 'WEBP', quality=QUALITY, method=6)
        print(f'{src.name:45} {src.stat().st_size // 1024:5} KB -> afk/{out.name} {out.stat().st_size // 1024} KB ({im.width}x{im.height})')


def main():
    optimize_afk()
    DST.mkdir(exist_ok=True)
    for src in sorted(SRC.iterdir()):
        if src.suffix.lower() not in ('.jpg', '.jpeg', '.png'):
            continue
        out = DST / f'{slugify(src.stem)}.webp'
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            if im.width > MAX_WIDTH:
                im = im.resize((MAX_WIDTH, round(im.height * MAX_WIDTH / im.width)), Image.LANCZOS)
            im.save(out, 'WEBP', quality=QUALITY, method=6)
        print(f'{src.name:45} {src.stat().st_size // 1024:5} KB -> {out.name} {out.stat().st_size // 1024} KB')


if __name__ == '__main__':
    sys.exit(main())
