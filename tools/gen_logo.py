"""Logo raster dari ikon titik Kemang Data (sama dengan favicon SVG di base.html).
Keluaran:
  assets/img/logo.png              512x512, dipakai schema Organization (Google butuh file gambar logo)
  assets/img/apple-touch-icon.png  180x180, ikon saat website disimpan di layar HP
  static/favicon.ico               16/32/48 px, favicon klasik di root (dibaca Google untuk hasil pencarian)
Jalankan: python tools/gen_logo.py (hanya perlu lagi kalau warna/bentuk logo berubah)."""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
TEAL, YEL = (14, 124, 123), (242, 200, 17)
# titik di grid 24x24 (sama persis dengan favicon SVG di src/layouts/base.html)
TITIK = [(5, 19, TEAL), (12, 19, TEAL), (12, 12, TEAL), (19, 19, TEAL), (19, 12, TEAL), (19, 5, YEL)]


def gambar(px, latar=(255, 255, 255, 255), margin=0.0):
    skala = 4  # gambar besar lalu diperkecil supaya tepi bulatan halus
    s = px * skala
    img = Image.new("RGBA", (s, s), latar)
    d = ImageDraw.Draw(img)
    isi = s * (1 - 2 * margin)
    k = isi / 24
    o = s * margin
    for x, y, c in TITIK:
        r = 2.6 * k
        cx, cy = o + x * k, o + y * k
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c + (255,))
    return img.resize((px, px), Image.LANCZOS)


gambar(512, margin=0.08).save(ROOT / "assets/img/logo.png", optimize=True)
gambar(180, margin=0.12).save(ROOT / "assets/img/apple-touch-icon.png", optimize=True)
gambar(48, latar=(0, 0, 0, 0)).save(ROOT / "static/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
print("OK: logo.png, apple-touch-icon.png, favicon.ico")
