#!/usr/bin/env python3
"""Baut aus dist/ eine Vorschau mit relativen Pfaden (für Artifact-Hosting unter Unterpfad). Nutzung: python3 scripts/make-preview.py"""
import re, shutil, pathlib
src, out = pathlib.Path('dist'), pathlib.Path('preview')
shutil.rmtree(out, ignore_errors=True); shutil.copytree(src, out)
def rel(html: str, prefix: str) -> str:
    html = re.sub(r'(?<![\w/])/(img|_astro)/', lambda m: f'{prefix}{"assets" if m.group(1)=="_astro" else m.group(1)}/', html)
    html = html.replace('href="/datenschutz/#', f'href="{prefix}datenschutz/#')
    html = html.replace('href="/favicon.svg"', f'href="{prefix}favicon.svg"')
    html = html.replace('href="/impressum/"', f'href="{prefix}impressum/"').replace('href="/datenschutz/"', f'href="{prefix}datenschutz/"')
    html = re.sub(r'href="/#', f'href="{prefix or "./"}#' if prefix == '' else f'href="{prefix}#', html)
    html = html.replace('href="/"', f'href="{prefix or "./"}"')
    # Vorschau-Hosting kennt keine Verzeichnis-Startseiten
    html = re.sub(r'href="((?:\.\./)*(?:impressum/|datenschutz/))', r'href="\1index.html', html)
    html = re.sub(r'href="((?:\.\./)+|\./)(#|")', r'href="\1index.html\2', html)
    return html
for f in out.rglob('*.html'):
    depth = len(f.relative_to(out).parts) - 1
    prefix = '../' * depth
    h = rel(f.read_text(), prefix)
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex">', 1)
    h = re.sub(r'(<title>.*?</title>)', r'\1<meta name="claude:search" content="Private Vorschau der Bandwebsite von Black Pearl, einer Live-Band mit Rock, Blues Rock, Country Rock und Country. Onepager im Vintage-Postkarten-Stil mit Band, Terminen, Fotos und Booking-Kontakt. Gelb markierte Stellen sind noch offene Angaben.">', h, count=1, flags=re.S)
    f.write_text(h)
(out / '_astro').rename(out / 'assets')
for c in (out / 'assets').glob('*.css'):
    c.write_text(c.read_text().replace('url(/_astro/', 'url(./'))
print('preview/ fertig')
