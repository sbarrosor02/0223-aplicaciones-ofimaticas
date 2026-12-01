"""Capturas «Así debe quedar» del taller de HTML del Tema 3.

Abre las soluciones de cada sesión (temario/soluciones/ut03-taller-html/sesion-N)
con el material del taller (web/descargas/taller-html) y las fotografía en
escritorio (1280 px) y en móvil (390 px). Comprueba además que en el móvil se
descarga la foto pequeña (valle-600.webp) gracias a srcset.

  web/assets/img/taller-html/s1-escritorio.jpg
  web/assets/img/taller-html/s2-movil.jpg
  web/assets/img/taller-html/s3-inicio-escritorio.jpg
  web/assets/img/taller-html/s3-galeria-escritorio.jpg
  web/assets/img/taller-html/s3-inicio-movil.jpg
  web/assets/img/taller-html/s3-galeria-movil.jpg

Necesita Playwright (pip install playwright && playwright install chromium).
Uso: python scripts/generar_resultados_taller_html.py
"""
import io
import shutil
import tempfile
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
SOL = RAIZ / 'temario' / 'soluciones' / 'ut03-taller-html'
MATERIAL = RAIZ / 'web' / 'descargas' / 'taller-html'
DESTINO = RAIZ / 'web' / 'assets' / 'img' / 'taller-html'

CAPTURAS = [  # (sesión, página, ancho de la ventana, archivo, alto máximo de la captura)
    ('sesion-1', 'index.html', 1280, 's1-escritorio.jpg', 2400),
    ('sesion-2', 'index.html', 390, 's2-movil.jpg', 3200),
    ('sesion-3', 'index.html', 1280, 's3-inicio-escritorio.jpg', 1800),
    ('sesion-3', 'galeria.html', 1280, 's3-galeria-escritorio.jpg', 1400),
    ('sesion-3', 'index.html', 390, 's3-inicio-movil.jpg', 2400),
    ('sesion-3', 'galeria.html', 390, 's3-galeria-movil.jpg', 2400),
]


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        b = pw.chromium.launch()
        for sesion, pagina, ancho, nombre, alto_max in CAPTURAS:
            carpeta = Path(tmp) / sesion
            if not carpeta.exists():
                shutil.copytree(MATERIAL, carpeta)
                for f in (SOL / sesion).iterdir():
                    shutil.copy(f, carpeta / f.name)
            ctx = b.new_context(viewport={'width': ancho, 'height': 800}, device_scale_factor=1)
            pg = ctx.new_page()
            pedidas = []
            pg.on('request', lambda r: pedidas.append(r.url.rsplit('/', 1)[-1]))
            pg.goto((carpeta / pagina).as_uri())
            pg.evaluate('() => Promise.all([...document.images].map(i => { i.loading = "eager"; return i.decode().catch(() => {}); }))')
            pg.wait_for_timeout(300)
            rotas = pg.evaluate('() => [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute("src"))')
            assert not rotas, (sesion, pagina, rotas)
            if pagina == 'index.html' and sesion != 'sesion-1':
                grande = 'valle-1200.webp' in pedidas
                pequena = 'valle-600.webp' in pedidas
                assert (pequena and not grande) if ancho < 600 else grande, (sesion, ancho, pedidas)
            png = pg.screenshot(full_page=True)
            ctx.close()
            im = Image.open(io.BytesIO(png)).convert('RGB')
            im = im.crop((0, 0, im.width, min(im.height, alto_max)))
            escala = min(1, (900 if ancho > 600 else 390) / im.width)
            im = im.resize((round(im.width * escala), round(im.height * escala)), Image.LANCZOS)
            im.save(DESTINO / nombre, 'JPEG', quality=82, optimize=True, progressive=True)
            print(f'{nombre:28s} {im.width} × {im.height}  {(DESTINO / nombre).stat().st_size // 1024} KB')
        b.close()


if __name__ == '__main__':
    main()
