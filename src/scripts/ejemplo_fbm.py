"""Ejemplo 1: superficie browniana fraccionaria (continua, no diferenciable) en [0,1]^2.

Ajuste en una malla 64x64 y evaluación del error sup en una malla 128x128.
Uso:  python src/scripts/ejemplo_fbm.py [--adam]
"""
import argparse

import numpy as np

from comun import guardar_csv, guardar_figura, plt, superficie
from cybenko.funciones import malla, superficie_fbm
from cybenko.redes import entrenar_adam, mejor_red

SEMILLA = 2026
NEURONAS = [8, 32, 128, 512, 2048]
HURST = [0.8, 0.5, 0.3]

ap = argparse.ArgumentParser()
ap.add_argument("--adam", action="store_true", help="comparar con entrenamiento por Adam (requiere torch)")
args = ap.parse_args()

nf = 128
X1, X2, X = malla(nf)
tr = np.zeros((nf, nf), bool)
tr[::2, ::2] = True
tr = tr.ravel()

filas, curvas, ejemplos_H03 = [], {}, {}
for H in HURST:
    y = superficie_fbm(nf, H, SEMILLA).ravel()
    curvas[H] = []
    for N in NEURONAS:
        red, e_sup = mejor_red(X[tr], y[tr], X, y, N)
        rmse = np.sqrt(np.mean((red(X) - y) ** 2))
        filas.append([H, N, red.escala, round(e_sup, 4), round(rmse, 4)])
        curvas[H].append(e_sup)
        print(f"H={H}  N={N:5d}  escala={red.escala:3.0f}  error sup={e_sup:.3f}  RMSE={rmse:.4f}")
        if H == 0.3:
            ejemplos_H03[N] = red(X).reshape(nf, nf)
    if H == 0.3:
        z03 = y.reshape(nf, nf)

guardar_csv(filas, "fbm_error_vs_N", ["H", "N", "escala", "error_sup", "rmse"])

fig, ax = plt.subplots(1, 4, figsize=(15, 3.8), subplot_kw={"projection": "3d"})
superficie(ax[0], X1, X2, z03, "Objetivo $f$ (fBm, $H=0.3$)")
for a, N in zip(ax[1:], [8, 128, 2048]):
    e = np.max(np.abs(ejemplos_H03[N] - z03))
    superficie(a, X1, X2, ejemplos_H03[N], f"$G$ con $N={N}$\n$\\|f-G\\|_\\infty={e:.3f}$")
guardar_figura(fig, "fbm_superficies")

fig = plt.figure(figsize=(5.2, 3.6))
for H in HURST:
    plt.loglog(NEURONAS, curvas[H], "o-", label=f"$H={H}$")
plt.xlabel("número de neuronas $N$")
plt.ylabel(r"$\|f-G\|_\infty$ (malla fina)")
plt.legend()
plt.grid(True, which="both", alpha=0.3)
guardar_figura(fig, "fbm_error_vs_N")

if args.adam:
    y = superficie_fbm(nf, 0.8, SEMILLA).ravel()
    for N in [32, 128, 512]:
        G = entrenar_adam(X[tr], y[tr], N)
        print(f"[Adam] H=0.8  N={N:4d}  error sup={np.max(np.abs(G(X) - y)):.3f}")
