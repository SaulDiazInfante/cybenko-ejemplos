r"""Diagrama del ciclo de entrenamiento de una red con una capa oculta (sec. 2.2).

La figura se dibuja en TikZ (ciclo_entrenamiento.tex, junto a este script) y se
exporta en cuatro formatos, todos a ancho de texto de SahuarUS (165.9 mm):

    PDF  vectorial, el que usa el manuscrito          (tectonic o pdflatex)
    SVG  vectorial, texto convertido en curvas         (PyMuPDF)
    EPS  vectorial, texto convertido en curvas         (Ghostscript, eps2write)
    PNG  mapa de bits a 300 dpi                        (Ghostscript, png16m)

Uso:
    python src/scripts/ciclo_entrenamiento.py
        ->  src/tex/figures/ciclo-entrenamiento.{pdf,svg,eps,png}

Requiere tectonic (o pdflatex), Ghostscript y PyMuPDF: están en environment.yml.
Para revisar la figura dentro de una página del artículo: notas/figura-loop/ (make).
"""
import shutil
import subprocess
import tempfile
from pathlib import Path

import pymupdf

import paths

NOMBRE = "ciclo-entrenamiento"
FUENTE = paths.scripts / "ciclo_entrenamiento.tex"
DPI = 300


def ejecutar(*orden):
    """Ejecuta una orden externa y muestra su salida solo si falla."""
    res = subprocess.run(orden, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(
            f"Falló: {' '.join(map(str, orden))}\n{res.stdout[-3000:]}\n{res.stderr[-3000:]}"
        )


def compilar_pdf(destino: Path) -> Path:
    """Compila la fuente TikZ en `destino` y devuelve la ruta del PDF."""
    if shutil.which("tectonic"):
        ejecutar("tectonic", "--chatter", "minimal", "--outdir", destino, FUENTE)
    elif shutil.which("pdflatex"):
        ejecutar("pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                 f"-output-directory={destino}", FUENTE)
    else:
        raise RuntimeError("Hace falta tectonic o pdflatex para compilar la figura.")
    return destino / (FUENTE.stem + ".pdf")


def ghostscript() -> str:
    for nombre in ("gs", "gswin64c", "gswin32c"):
        if shutil.which(nombre):
            return nombre
    raise RuntimeError("Hace falta Ghostscript (gs) para el EPS y el PNG.")


def exportar_eps(pdf: Path, eps: Path):
    # -dNoOutputFonts: el texto sale como curvas (el EPS no depende de fuentes).
    ejecutar(ghostscript(), "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE",
             "-sDEVICE=eps2write", "-dEPSCrop", "-dNoOutputFonts",
             f"-sOutputFile={eps}", pdf)


def exportar_png(pdf: Path, png: Path):
    ejecutar(ghostscript(), "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE",
             "-sDEVICE=png16m", f"-r{DPI}",
             "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4",
             f"-sOutputFile={png}", pdf)


def exportar_svg(pdf: Path, svg: Path):
    with pymupdf.open(pdf) as doc:
        if doc.page_count != 1:
            raise RuntimeError(f"Se esperaba una página y hay {doc.page_count}.")
        svg.write_text(doc[0].get_svg_image(text_as_path=True), encoding="utf-8")


def main():
    paths.figures.mkdir(parents=True, exist_ok=True)
    salida = {ext: paths.figures / f"{NOMBRE}.{ext}" for ext in ("pdf", "svg", "eps", "png")}
    with tempfile.TemporaryDirectory() as tmp:
        pdf = compilar_pdf(Path(tmp))
        shutil.copyfile(pdf, salida["pdf"])
    exportar_eps(salida["pdf"], salida["eps"])
    exportar_png(salida["pdf"], salida["png"])
    exportar_svg(salida["pdf"], salida["svg"])
    for ruta in salida.values():
        print(f"{ruta.relative_to(paths.root)}  ({ruta.stat().st_size / 1024:.0f} KiB)")


if __name__ == "__main__":
    main()
