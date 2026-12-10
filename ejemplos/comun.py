"""Utilidades comunes de los scripts de ejemplos."""
import csv
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
FIGURAS = RAIZ / "figuras"
RESULTADOS = RAIZ / "resultados"

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

plt.rcParams.update({"font.size": 10, "savefig.bbox": "tight"})


def guardar_figura(fig, nombre):
    """Guarda en PDF (para Overleaf) y PNG (vista rápida)."""
    FIGURAS.mkdir(exist_ok=True)
    fig.savefig(FIGURAS / f"{nombre}.pdf")
    fig.savefig(FIGURAS / f"{nombre}.png", dpi=110)
    plt.close(fig)


def guardar_csv(filas, nombre, encabezado):
    RESULTADOS.mkdir(exist_ok=True)
    with open(RESULTADOS / f"{nombre}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(encabezado)
        w.writerows(filas)


def superficie(ax, X1, X2, Z, titulo):
    ax.plot_surface(X1, X2, Z, cmap="viridis", linewidth=0, rstride=2, cstride=2)
    ax.set_title(titulo)
    ax.set_zlim(0, 1)
