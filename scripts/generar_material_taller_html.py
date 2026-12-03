"""Genera el material del taller de HTML del Tema 3 (En clase).

  web/descargas/taller-html/            lo que usa el editor en vivo de la página
      img/logo.png                      logotipo de Cerezo Rock con transparencia (300 × 300)
      img/valle-1200.webp               foto principal, 1200 × 800
      img/valle-600.webp                la misma foto, 600 × 400 (para el móvil, srcset)
      img/escenario.webp                galería, 900 × 600
      img/guitarra.webp                 galería, 900 × 600
      img/auriculares.webp              galería, 900 × 600
      img/mando.webp                    para los ejemplos de la página (Jerte Gaming Cup), 300 × 200
      favicon.ico                       icono de la pestaña
      lighthouse/lenta.html             página de demostración mal hecha (para Lighthouse)
      lighthouse/rapida.html            la misma página bien hecha
      lighthouse/valle-grande.jpg       foto enorme (2400 × 1600) que usa lenta.html
  web/descargas/taller-html-material.zip
      taller-html/  lo mismo, más textos.txt (los textos que hay que copiar) y LEEME.txt

Todas las imágenes son inventadas y salen del material del 3.5 y de la práctica
guiada de GIMP (exportar-foto.jpg, exportar-logo-transparente.png,
gimp-guiada-material.zip, gimp-control-material.zip y capas-mando.jpg).

Lighthouse no analiza páginas abiertas desde el disco: por eso las dos páginas
de demostración se publican y el alumnado las analiza en GitHub Pages.

Uso: python scripts/generar_material_taller_html.py
"""
import io
import zipfile
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
DESC = RAIZ / 'web' / 'descargas'
DESTINO = DESC / 'taller-html'
ZIP = DESC / 'taller-html-material.zip'

TEXTOS = '''TEXTOS DE LA WEB DE CEREZO ROCK
Cópialos y pégalos en tu index.html para no perder tiempo escribiendo.

Nombre del grupo:
Cerezo Rock

Frase de presentación:
Rock desde el Valle del Jerte. Cuatro amigos, un local de ensayo en Cabezuela y muchas ganas de hacer ruido.

Próximos conciertos:
Sábado 17 de abril de 2027 · Cabezuela del Valle · Festival del valle
Sábado 15 de mayo de 2027 · Navaconcejo · Fiesta de la primavera
Sábado 12 de junio de 2027 · Jerte · Fiestas de verano

Contacto (dirección de ejemplo, no existe):
cerezorock@example.com

Pies de foto de la galería:
escenario.webp   El escenario, listo para la prueba de sonido.
guitarra.webp    La guitarra acústica de las baladas.
auriculares.webp Los auriculares del local de ensayo.

Créditos (la cita de la foto del valle es inventada, para practicar):
Foto del valle: «Valle en primavera» · Ana Pérez · CC BY 4.0 · Wikimedia Commons
Enlace a la licencia: https://creativecommons.org/licenses/by/4.0/deed.es
Resto de imágenes: Cerezo Rock, 2027.
'''

LEEME = '''TALLER DE HTML · Tema 3 · 0223 Aplicaciones ofimáticas

1. Descomprime esta carpeta en Tema3_Proyecto/taller-html.
2. Dentro crearás tú index.html (sesión 1), galeria.html y estilo.css (sesión 3).
3. Las imágenes están en img/ ya preparadas para la web: no las renombres.
4. textos.txt tiene los textos de la página para copiar y pegar.

Imágenes:
  img/logo.png          300 × 300  (PNG con transparencia)
  img/valle-1200.webp  1200 × 800
  img/valle-600.webp    600 × 400  (la misma, para el móvil)
  img/escenario.webp    900 × 600
  img/guitarra.webp     900 × 600
  img/auriculares.webp  900 × 600
  img/mando.webp        300 × 200  (la de los ejemplos de la página)
  favicon.ico           icono de la pestaña
'''


def del_zip(nombre_zip, interno):
    with zipfile.ZipFile(DESC / nombre_zip) as z:
        return Image.open(io.BytesIO(z.read(interno))).convert('RGB')


def recortar(im, ancho, alto):
    """Recorta al centro a la proporción ancho:alto y escala."""
    return ImageOps.fit(im, (ancho, alto), Image.LANCZOS)


def imagenes():
    out = {}
    logo = Image.open(DESC / 'exportar-logo-transparente.png').convert('RGBA')
    out['img/logo.png'] = logo.resize((300, 300), Image.LANCZOS)
    valle = Image.open(DESC / 'exportar-foto.jpg').convert('RGB')
    out['img/valle-1200.webp'] = recortar(valle, 1200, 800)
    out['img/valle-600.webp'] = recortar(valle, 600, 400)
    esc = del_zip('gimp-guiada-material.zip', 'gimp-guiada/guiada-escenario.jpg')
    esc = esc.rotate(-2.8, resample=Image.BICUBIC)              # endereza el suelo
    w, h = esc.size
    esc = esc.crop((int(w * .11), int(h * .07), int(w * .95), int(h * .93)))
    esc = ImageEnhance.Brightness(ImageOps.autocontrast(esc, cutoff=1)).enhance(1.25)
    out['img/escenario.webp'] = recortar(esc, 900, 600)
    out['img/guitarra.webp'] = recortar(del_zip('gimp-guiada-material.zip', 'gimp-guiada/guiada-guitarra.jpg'), 900, 600)
    out['img/auriculares.webp'] = recortar(del_zip('gimp-control-material.zip', 'gimp-control/pc-auriculares.jpg'), 900, 600)
    out['img/mando.webp'] = recortar(Image.open(DESC / 'capas-mando.jpg').convert('RGB'), 300, 200)
    return out, logo


def guardar(im, ruta):
    buf = io.BytesIO()
    if ruta.endswith('.png'):
        im.save(buf, 'PNG', optimize=True)
    else:
        im.save(buf, 'WEBP', quality=78, method=6)
    return buf.getvalue()


def favicon(logo):
    cuadro = logo.crop(logo.getbbox()) if logo.getbbox() else logo
    # Solo las cerezas: la mitad de arriba del logotipo (sin el texto).
    w, h = cuadro.size
    cerezas = cuadro.crop((0, 0, w, int(h * .72)))
    lienzo = Image.new('RGBA', (max(cerezas.size),) * 2, (0, 0, 0, 0))
    lienzo.paste(cerezas, ((lienzo.width - cerezas.width) // 2, (lienzo.height - cerezas.height) // 2))
    buf = io.BytesIO()
    lienzo.save(buf, 'ICO', sizes=[(16, 16), (32, 32), (48, 48)])
    return buf.getvalue()

LENTA = """<html>
<head>
<style>
  body { font-family: Arial, sans-serif; }
  p { color: #c8c8c8; }
</style>
</head>
<body>
<h1>Jerte Gaming Cup</h1>
<p>El torneo de videojuegos del IES Valle del Jerte. Se juega en el aula 12 los viernes por la tarde.</p>
<img src="valle-grande.jpg" style="width: 600px">
<p>Así es la sala del torneo:</p>
<img src="../img/escenario.webp" style="width: 300px">
<p>Para apuntarte, pulsa <a href="#">aquí</a>.</p>
</body>
</html>
"""

RAPIDA = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Jerte Gaming Cup</title>
  <meta name="description" content="El torneo de videojuegos del IES Valle del Jerte.">
  <link rel="icon" href="../favicon.ico">
  <style>
    body { font-family: Arial, sans-serif; color: #222; max-width: 40rem; margin: 0 auto; padding: 1rem; }
    img { max-width: 100%; height: auto; }
  </style>
</head>
<body>
  <h1>Jerte Gaming Cup</h1>
  <p>El torneo de videojuegos del IES Valle del Jerte. Se juega en el aula 12 los viernes por la tarde.</p>
  <img src="../img/valle-1200.webp"
       srcset="../img/valle-600.webp 600w, ../img/valle-1200.webp 1200w"
       sizes="(max-width: 40rem) 100vw, 40rem"
       alt="El valle en primavera: montañas, un río y cerezos en flor" width="1200" height="800">
  <p>Así es la sala del torneo:</p>
  <img src="../img/escenario.webp" alt="Escenario con batería, dos amplificadores y focos de colores"
       width="900" height="600">
  <p><a href="mailto:gamingcup@example.com">Apúntate por correo</a>.</p>
</body>
</html>
"""


def demo_lighthouse():
    carpeta = DESTINO / 'lighthouse'
    carpeta.mkdir(parents=True, exist_ok=True)
    valle = Image.open(DESC / 'exportar-foto.jpg').convert('RGB')
    recortar(valle, 2400, 1600).save(carpeta / 'valle-grande.jpg', 'JPEG', quality=95)
    (carpeta / 'lenta.html').write_text(LENTA, encoding='utf-8')
    (carpeta / 'rapida.html').write_text(RAPIDA, encoding='utf-8')
    print('lighthouse/valle-grande.jpg', (carpeta / 'valle-grande.jpg').stat().st_size // 1024, 'KB')


def main():
    imgs, logo = imagenes()
    archivos = {ruta: guardar(im, ruta) for ruta, im in imgs.items()}
    archivos['favicon.ico'] = favicon(logo)
    for ruta, datos in archivos.items():
        p = DESTINO / ruta
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(datos)
    extra = {'textos.txt': TEXTOS.replace('\n', '\r\n').encode('utf-8-sig'),
             'LEEME.txt': LEEME.replace('\n', '\r\n').encode('utf-8-sig')}
    with zipfile.ZipFile(ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
        for ruta, datos in sorted({**archivos, **extra}.items()):
            info = zipfile.ZipInfo('taller-html/' + ruta, date_time=(2026, 12, 1, 9, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, datos)
    for ruta, datos in sorted(archivos.items()):
        print(f'{ruta:24s} {len(datos) // 1024:4d} KB')
    print(ZIP.relative_to(RAIZ), ZIP.stat().st_size // 1024, 'KB')
    demo_lighthouse()


if __name__ == '__main__':
    main()
