"""Convierte a .odt el material de partida de las prácticas del Tema 2.

Desde el 14/12/2026 las prácticas del Tema 2 (PC1-PC3, carta y taller) se hacen
con LibreOffice Writer, y desde el 15/12/2026 los boletines traen también los pasos de Writer. Los .docx siguen siendo la fuente (los generan otros
scripts); este script saca de cada uno su copia .odt en web/descargas/.

Uso: python scripts/convertir_material_writer.py
Necesita LibreOffice (soffice) en el PATH.
"""
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DESCARGAS = RAIZ / 'web' / 'descargas'
MATERIAL = ['pc1-material-partida.docx', 'pc2-material-partida.docx',
            'carta-contenido.docx', 't1-pedidos.docx',
            # Desde el 15/12/2026, también los documentos de partida de los boletines 2.2 y 2.4
            'cv-datos-sin-formato.docx', 'dossier-proyectos-sin-estructurar.docx']


def main():
    soffice = shutil.which('soffice') or shutil.which('libreoffice')
    if not soffice:
        sys.exit('No encuentro LibreOffice (soffice) en el PATH.')
    with tempfile.TemporaryDirectory() as perfil, tempfile.TemporaryDirectory() as salida:
        origenes = [str(DESCARGAS / m) for m in MATERIAL]
        subprocess.run([soffice, f'-env:UserInstallation=file://{perfil}', '--headless',
                        '--convert-to', 'odt', '--outdir', salida, *origenes],
                       check=True, capture_output=True)
        for m in MATERIAL:
            odt = Path(salida) / (Path(m).stem + '.odt')
            if not odt.exists():
                sys.exit(f'No se ha generado {odt.name}')
            with zipfile.ZipFile(odt) as z:   # comprobación mínima: es un ODF de texto
                assert z.read('mimetype') == b'application/vnd.oasis.opendocument.text'
            shutil.copy(odt, DESCARGAS / odt.name)
            print('ok', odt.name)


if __name__ == '__main__':
    main()
