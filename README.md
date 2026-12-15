# 0223 · Aplicaciones ofimáticas

Material didáctico del módulo profesional **0223 Aplicaciones ofimáticas** del
CFGM de Sistemas Microinformáticos y Redes (IES Valle del Jerte, Cáceres).
1.º curso, 7 h/semana, curso 2026/2027.

Currículo: **Decreto 272/2009**, de 28 de diciembre (DOE nº 1, 4 de enero de
2010). Los RA y CE se transcriben literalmente del decreto.

## Estructura

```
temario/     apuntes y material de cada tema (utNN-*.md con cabecera YAML)
practicas/   enunciados y plantillas de prácticas
examenes/    pruebas escritas y soluciones — NO se publica (en .gitignore)
web/         sitio del módulo, un apartado por tema
```

### web/

```
web/
├── index.html          portada: listado de temas
├── temas/utNN.html      una página por tema
├── assets/estilo.css    hoja de estilos (copia compartida con 0221)
└── datos/temas.json     índice de temas
```

Al crear o modificar un tema en `temario/` hay que: (1) generar/actualizar
`web/temas/utNN.html`, (2) actualizar `web/datos/temas.json` y (3) regenerar
`web/index.html`.

## Estado

- **Tema 0 — Presentación y evaluación inicial**: publicado.
  Prueba diagnóstica autocorregible en `web/temas/ut00.html`. No evalúa RA ni CE
  y no cuenta para la nota.
- **Tema 1 — Instalación y actualización (RA1)**: publicado.
- **Tema 2 — Procesadores de texto (RA2, 60 h)**: en progreso. Al ser el bloque
  más grande del módulo se reparte en **siete subtemas** (2.1 a 2.7), cada uno
  con su propio archivo en `temario/` y su propia página en `web/temas/`
  (`ut02-1.html`…`ut02-7.html`), enlazados desde una página índice de tema
  (`web/temas/ut02.html`). Delante hay un subtema 2.0 de repaso (primer
  documento, edición básica), no evaluable y con horas no oficiales, para
  quien no llegue con ese nivel. Subtemas 2.0 a 2.7 publicados, con
  sus tres prácticas de control (PC3: proyecto final, manual con macros). Los
  boletines de ejercicios de cada bloque (`web/temas/ut02-ejercicios.html`),
  con un hilo conductor único (construir el propio currículum vitae), son el
  **trabajo diario** del RA2 junto con el taller T1–T5. Las prácticas P2.x.y de
  cada subtema se retiraron el 29/10/2026 sin llegar a hacerse.
- **Prácticas del Tema 2 en LibreOffice Writer** (desde el 14/12/2026, al
  acabarse las licencias de Office): PC1–PC3, el taller T1–T5 y la carta se hacen
  y se entregan en Writer (`.odt` y `.ott`; macros en LibreOffice Basic). Las rutas
  de menú son las de LibreOffice 24.2 en español con la interfaz de menús. El
  material `.docx` sigue siendo la fuente; sus copias `.odt` se generan con
  `scripts/convertir_material_writer.py`.
- **Teoría y boletines del Tema 2 en Word y en Writer** (desde el 15/12/2026): las
  páginas `ut02-0` a `ut02-7` y `ut02-bloque-0` a `ut02-bloque-7` traen las dos
  versiones y el alumnado elige con un selector (por defecto, Writer). Lo que cambia
  según el programa va marcado con `class="v-word"` / `class="v-writer"` (en línea con
  `<span>`, o en bloques enteros). `web/assets/programa.css` y `programa.js` son solo de
  este repositorio (no se replican en 0221); `actualizar_aula.py` los enlaza en las
  páginas que usan esas clases. Sin JavaScript, y en el PDF de teoría, salen las dos
  versiones con su etiqueta. Las rutas, atajos y nombres de Writer están comprobados
  con los textos de LibreOffice 24.2 en español.
- Taller de maquetación (T1–T5, trabajo diario) y caso práctico de la carta
  de un restaurante, con entrega en Moodle. Guía en
  `temario/ut02-taller-maquetacion.md`.
- Ejercicios guiados: bloques 2.0–2.7 disponibles. Reto en equipo «El documento
  saboteado» (formativo, 1 sesión; solucionario en `temario/soluciones/`). Práctica de control PC1
  publicada con especificaciones concretas y material descargable. Mapa de la
  cinta de Word disponible como recurso de consulta.
- **Examen de repaso del Tema 2** (`web/temas/ut02-examen-repaso.html`): versión R
  del examen práctico para casa, con pistas por bloque, material y un
  autocorrector (`web/herramientas/ut02-autocorrector.html`) que solo conoce esa
  versión. Se genera desde `examenes/ut02/repaso_web.py` (privado).
- **Itinerario de incorporación al Tema 2** (`web/temas/ut02-incorporacion.html`):
  guía para quien llega con el tema terminado. Ordena en siete etapas las mismas
  tareas del grupo (bloques 2.0–2.7, taller, PC1–PC3 y carta), con el calendario
  de entregas del curso 2026/27 (del 18/12/2026 al 12/02/2027, prueba la semana
  del 15/02/2027). La pareja del bloque 2.6 la fija el profesor. No lleva nombres
  ni datos de ningún alumno.
- **Itinerario de incorporación al Tema 3** (`web/temas/ut03-incorporacion.html`):
  continúa el del Tema 2. Seis etapas con las mismas tareas del grupo (bloques
  3.1–3.6, P3.1–P3.6, práctica guiada y punto de control), entregas del 19/02/2027
  al 09/04/2027 y prueba la semana del 12/04/2027. Sin datos de ningún alumno.
- **Tema 3 — Imagen digital (RA5, 28 h)**: en progreso. Seis subtemas (3.1 a
  3.6) con GIMP 3 como editor y un **laboratorio de imagen** propio
  (`web/temas/laboratorio-imagen.html`) para los conceptos. Ejercicios guiados
  con el hilo de una banda o un estudio de videojuegos. Publicados: 3.1 a
  3.6, laboratorio (9 herramientas: metadatos EXIF, histograma y niveles, capas
  y modos de fusión, conversor de formatos, tamaños para redes e impresión, entre
  otras) y bloques 3.1 a 3.6 de ejercicios, práctica guiada de GIMP, punto de
  control y taller de HTML. Pendiente: instrumentos de calificación. Las imágenes de práctica
  son inventadas y se generan con
  `scripts/generar_fotos_retoque.py`, `scripts/generar_documento_fotografiado.py`,
  `scripts/generar_material_capas.py` y `scripts/generar_material_exportar.py`;
  la plantilla web del 3.6, con `scripts/generar_plantilla_web.py`; el material de
  la práctica guiada de GIMP y del punto de control, con
  `scripts/generar_material_gimp.py` (sus imágenes de resultado, con
  `scripts/generar_resultados_gimp.py`).
  **Taller de HTML** (En clase, formativo, 3 sesiones): la web de un grupo
  inventado escrita a mano, con editor en vivo y comprobación en cada paso
  (`web/temas/ut03-taller-html.html`). Material con
  `scripts/generar_material_taller_html.py`; capturas con
  `scripts/generar_resultados_taller_html.py`; soluciones en
  `temario/soluciones/ut03-taller-html/`.
- Resto de temas (4 a 10): pendientes.

## Navegación del aula

La portada muestra solo los temas. Cada tema tiene su página (`web/temas/utNN.html`)
con cinco secciones: **Teoría** (los subtemas), **Ejercicios** (una página por
bloque, `utNN-bloque-K.html`, con el índice y las normas de entrega en
`utNN-ejercicios.html`), **Prácticas**, **Preparar el examen** (`utNN-examen.html`)
y **En clase** (retos y prácticas en equipo). Las secciones se definen en
`web/datos/temas.json` → `secciones`. La teoría de cada tema se descarga en PDF
(`web/descargas/teoria/utNN-teoria.pdf`, generado con `scripts/generar_pdf_teoria.py`).
El catálogo `web/recursos.html` reúne el material y las descargas con filtros y búsqueda.
Es la misma organización que la web de 0221 (revisión del 18/11/2026).

Después de añadir o modificar páginas, ejecutar
`python scripts/actualizar_aula.py` para actualizar portada, catálogo e índices.
Consulta [la organización y el mantenimiento](docs/organizacion-aula.md).

### Calificación

`web/temas/calificacion.html` resume para el alumnado los capítulos 7 y 8 de
la programación: peso de cada RA, instrumentos (50 % pruebas, 40 % casos
prácticos, 10 % trabajo diario; RA9 dual con 40 % de empresa), requisitos para
aprobar, cálculo de las evaluaciones parciales y recuperaciones, con una
calculadora orientativa. Los pesos están también en `web/datos/temas.json`
(clave `calificacion`), y cada tema declara en `instrumentos` qué actividades
cuentan en cada instrumento: `actualizar_aula.py` genera con eso el recuadro
*Cómo se califica este tema* de la portada de cada tema.

### Dirección publicada

<https://sbarrosor02.github.io/0223-aplicaciones-ofimaticas/>

Se despliega sola: el workflow `.github/workflows/pages.yml` publica la carpeta
`web/` en GitHub Pages con cada `push` a `main` que la toque. Es HTML/CSS plano,
sin dependencias ni build; también se abre con doble clic desde el disco.
