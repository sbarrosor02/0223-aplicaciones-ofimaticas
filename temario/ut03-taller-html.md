---
modulo: "0223"
ut: "3"
titulo: "Taller de HTML: la web de Cerezo Rock, desde cero"
ra: "RA5"
ce: ["f"]
horas: 3
evaluacion: 1
estado: publicado
actualizado: 2026-12-03
---

# Taller de HTML — la web de Cerezo Rock, desde cero

Página: `web/temas/ut03-taller-html.html` (sección **En clase** del tema 3).
Formativo: no cuenta para la nota ni se entrega. Amplía el apartado 2 del 3.6
(publicar en una página web), donde el alumnado solo rellenaba una plantilla:
aquí escribe la página a mano, etiqueta a etiqueta.

## Material

- `web/descargas/taller-html-material.zip` y `web/descargas/taller-html/`
  (la carpeta la usa el editor en vivo de la página), generados con
  `python scripts/generar_material_taller_html.py`: logotipo PNG 300 × 300, foto
  del valle en WebP a 1200 y 600 px, tres fotos de galería 900 × 600, favicon,
  `textos.txt` con los textos para copiar y `LEEME.txt`. Todo inventado, del
  material del 3.5 y de la práctica guiada de GIMP. Grupo inventado: Cerezo Rock.
- Capturas «Así debe quedar»: `web/assets/img/taller-html/`, generadas con
  `python scripts/generar_resultados_taller_html.py` a partir de las soluciones
  (comprueba además que no hay imágenes rotas y que el móvil descarga
  `valle-600.webp`).
- Soluciones de cada sesión: `temario/soluciones/ut03-taller-html/sesion-1..3/`.

## Guion (3 sesiones de 1 h)

1. **Tu primera página.** Etiquetas y atributos; estructura mínima (`<!DOCTYPE>`,
   `html lang`, `head`, `meta charset`, `title`, `body`); `h1`, `h2`, `p`,
   `strong`, `ul`/`li`; `img` con `src` relativa, `alt`, `width` y `height`
   (y una imagen rota que arreglar); enlace `mailto:` y comentarios. Guardar
   `index.html` en UTF-8 con el Bloc de notas y abrirlo con doble clic.
2. **La galería y las imágenes para la web.** `figure`/`figcaption` y
   `loading="lazy"`; `srcset` y `sizes` con las dos versiones de la foto (F12 >
   Red en modo móvil); créditos con la cita (título, autor, licencia y fuente)
   y enlace a la licencia; `link rel="icon"`. Peso total con F12 > Red.
3. **Dos páginas y un poco de estilo.** `galeria.html` y un menú `nav` con
   enlaces relativos; `meta viewport`; hoja `estilo.css` enlazada con `link`:
   letra y colores, ancho máximo centrado, `img { max-width: 100%; height: auto }`,
   menú con aspecto de botones y galería con `grid`. Revisión con el validador
   del W3C (entrada directa) y con Lighthouse sobre dos páginas de
   demostración publicadas (`web/descargas/taller-html/lighthouse/lenta.html`
   y `rapida.html`: Lighthouse no analiza archivos abiertos desde el disco).
   Repaso con la tabla de errores típicos y la lista de comprobación, y
   **reto final de depuración**: la web de la Jerte Gaming Cup con 8 fallos
   (charset, llave CSS, `</h1>`, href con tilde, ruta en mayúsculas, srcset sin
   `w`, alt vacío y `mailto:`), con contador «Arreglados X de 8».

Cada paso empieza con **«Cómo se usa»** (para qué sirve cada etiqueta, dónde va
y los fallos típicos) y uno o dos **ejemplos** con su código y cómo se ven, sobre
otro tema (el torneo Jerte Gaming Cup, con `img/mando.webp`), para que lo adapten
a Cerezo Rock en vez de copiarlo. Después viene un **editor en vivo** (código a la izquierda,
resultado a la derecha) con el material del taller y un botón *Comprobar* que
revisa lo que se pide (etiquetas, atributos, rutas que existen) sin enseñar la
solución. *Comprobar* avisa además de etiquetas sin cerrar (con el número de
línea), cierres que sobran y llaves `{ }` desparejadas en el CSS. Cada editor
puede **traer el código del paso anterior** y **descargar** el archivo
(`index.html` o `galeria.html`).

## Decisiones (01/12/2026)

- Pedido por el profesor: «algo de HTML básico» ligado al último bloque del
  tema, en formato taller paso a paso, 3 sesiones, formativo.
- Va en **En clase** y no en Ejercicios: se hace en el aula, guiado, y no tiene
  entrega en Moodle. Al final se enseña al profesor en el navegador.
- Con este taller el tema 3 suma 35 sesiones (la programación da 28; ya eran
  32 con la práctica guiada y el punto de control).
- Se usa el Bloc de notas porque es lo que hay seguro en el aula. Si está
  instalado Visual Studio Code o Notepad++, mejor (colores y autocompletado).
- 03/12/2026: el profesor pide ejemplos de uso («no te dice cómo usar `<h1>`»).
  Se añaden «Cómo se usa» y ejemplos con resultado en los nueve pasos; los
  bloques de código que eran la solución de Cerezo Rock se cambian por ejemplos
  de otro tema.
- 03/12/2026: se añaden traer el paso anterior y descargar, el aviso de
  etiquetas y llaves sin cerrar, el validador del W3C y Lighthouse (paso 10) y
  el reto final de depuración (paso 12). Lighthouse probado en local con las
  dos páginas de demostración: la mal hecha saca 47 en accesibilidad y 73 en
  SEO; la bien hecha, 100 en las cuatro categorías.
