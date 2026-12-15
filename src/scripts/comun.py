"""Utilidades comunes de los scripts de ejemplos.

Las rutas siguen la estructura de showyourwork:
  src/tex/figures/  figuras generadas (se suben a Overleaf)
  src/tex/output/   tablas CSV y fragmentos .tex generados (se suben a Overleaf)

Los nombres de archivo usan guiones (convención del manuscrito):
``guardar_figura(fig, "sir_superficies")`` escribe ``sir-superficies.pdf``.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import paths  # noqa: E402

FIGURAS = paths.figures
RESULTADOS = paths.output
DPI_PNG = 300  # SahuarUS pide PNG o EPS con al menos 300 dpi

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

plt.rcParams.update({"font.size": 10, "savefig.bbox": "tight"})


def _nombre(nombre):
    return nombre.replace("_", "-").lower()


def guardar_figura(fig, nombre):
    """Guarda en PDF (para el manuscrito) y PNG a 300 dpi (para la revista)."""
    FIGURAS.mkdir(parents=True, exist_ok=True)
    base = _nombre(nombre)
    fig.savefig(FIGURAS / f"{base}.pdf")
    fig.savefig(FIGURAS / f"{base}.png", dpi=DPI_PNG)
    plt.close(fig)


def _celda_tex(valor):
    """Números con siunitx (\\num agrupa miles: 10000 -> 10 000); texto tal cual."""
    if isinstance(valor, (int, float)) and not isinstance(valor, bool):
        return rf"\num{{{valor}}}"
    return str(valor).replace("_", r"\_")


def guardar_csv(filas, nombre, encabezado):
    """Guarda la tabla en CSV y como fragmento LaTeX (``tabular``) en output/.

    En el manuscrito: ``\\variable{output/sir-error-vs-n.tex}``.
    """
    RESULTADOS.mkdir(parents=True, exist_ok=True)
    base = _nombre(nombre)
    with open(RESULTADOS / f"{base}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(encabezado)
        w.writerows(filas)

    lineas = [
        "% Generado automáticamente por src/scripts; no editar a mano.",
        r"\begin{tabular}{" + "r" * len(encabezado) + "}",
        r"\hline",
        " & ".join(_celda_tex(c) for c in encabezado) + r" \\",
        r"\hline",
    ]
    lineas += [" & ".join(_celda_tex(c) for c in fila) + r" \\" for fila in filas]
    lineas += [r"\hline", r"\end{tabular}", ""]
    (RESULTADOS / f"{base}.tex").write_text("\n".join(lineas), encoding="utf-8")


def superficie(ax, X1, X2, Z, titulo):
    ax.plot_surface(X1, X2, Z, cmap="viridis", linewidth=0, rstride=2, cstride=2)
    ax.set_title(titulo)
    ax.set_zlim(0, 1)
