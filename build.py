"""Builds docs/ (the installable iPhone web app) from app.html."""
from pathlib import Path
from PIL import Image, ImageDraw
root = Path(__file__).parent
src = (root / "app.html").read_text()
head, body = src.split("<!--BODY-->", 1)
page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Gallery Log">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#F1F3F1" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#101412" media="(prefers-color-scheme: dark)">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<link rel="icon" href="icons/icon-192.png">
<style>:root{{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
{head.strip()}
</head>
<body>
{body.strip()}
</body>
</html>
"""
docs = root / "docs"; (docs / "icons").mkdir(parents=True, exist_ok=True)
(docs / "index.html").write_text(page)
(docs / ".nojekyll").write_text("")

def icon(size, path):
    s = 4; S = size * s
    im = Image.new("RGB", (S, S), "#1E5A4C"); d = ImageDraw.Draw(im)
    m = int(S * .22); w = int(S * .045)
    d.rectangle([m, m, S - m, S - m], outline="#F1F3F1", width=w)
    i = m + int(S * .09)
    d.rectangle([i, i, S - i, S - i], fill="#2F7564")
    d.polygon([(i, S - i), (int(S*.42), int(S*.5)), (int(S*.55), int(S*.63)), (int(S*.63), int(S*.55)), (S - i, S - i)], fill="#F1F3F1")
    r = int(S * .05); cx, cy = int(S * .62), int(S * .38)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#F2C14E")
    im.resize((size, size), Image.LANCZOS).save(path)
for n in (180, 192, 512): icon(n, docs / "icons" / f"icon-{n}.png")
print("built", docs)
