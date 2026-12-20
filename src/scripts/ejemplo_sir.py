"""Ejemplo 2: tamaño final de una epidemia SIR con vacunación, z(R0, p).

Modelo conocido con solución exacta (Kermack-McKendrick + función W de Lambert);
continua pero no diferenciable sobre el umbral de inmunidad de rebaño R0 (1-p) = 1.
Dominio: R0 en [0.5, 5], p en [0, 1], reescalado a [0,1]^2.
Uso:  python src/scripts/ejemplo_sir.py [--adam]
"""
import argparse

import numpy as np
from matplotlib.colors import LightSource, ListedColormap, Normalize

from comun import guardar_csv, guardar_figura, plt
from cybenko.funciones import R0_MAX, R0_MIN, malla, sir_en_cubo, tamano_final_sir
from cybenko.redes import entrenar_adam, mejor_red

NEURONAS = [8, 32, 128, 512, 2048]

ap = argparse.ArgumentParser()
ap.add_argument("--adam", action="store_true", help="comparar con entrenamiento por Adam (requiere torch)")
args = ap.parse_args()

nf = 128
X1, X2, X = malla(nf)
tr = np.zeros((nf, nf), bool)
tr[::2, ::2] = True
tr = tr.ravel()
y = sir_en_cubo(X)
R0 = R0_MIN + (R0_MAX - R0_MIN) * X1
P = X2

filas, errores, redes = [], [], {}
for N in NEURONAS:
    red, e_sup = mejor_red(X[tr], y[tr], X, y, N)
    rmse = np.sqrt(np.mean((red(X) - y) ** 2))
    filas.append([N, red.escala, round(e_sup, 4), round(rmse, 5)])
    errores.append(e_sup)
    redes[N] = red
    print(f"N={N:5d}  escala={red.escala:3.0f}  error sup={e_sup:.4f}  RMSE={rmse:.5f}")
guardar_csv(filas, "sir_error_vs_N", ["N", "escala", "error_sup", "rmse"])

# Figura 1: superficie exacta, aproximación y error
N_vis = 512
G = redes[N_vis](X).reshape(nf, nf)
Z = y.reshape(nf, nf)
# Vista desde R0 bajo y p bajo: muestra la cúpula de z(R0, p), su caída hacia
# el umbral y la meseta z = 0 al fondo. El eje z se mueve a la arista izquierda
# para no chocar con el tercer panel.
VISTA = dict(elev=20, azim=-60)
# Sombreado por iluminación: el relieve se lee por la luz, no solo por el color.
LUZ = LightSource(azdeg=315, altdeg=35)
# Paleta plasma sin el extremo amarillo claro, para que las curvas de nivel
# altas se distingan sobre el fondo blanco.
PALETA = ListedColormap(plt.get_cmap("plasma")(np.linspace(0.0, 0.88, 256)))
# Las curvas de nivel se proyectan en un piso por debajo de z = 0 para que la
# meseta (sin epidemia) no las tape.
PISO = -0.45
# Sin aristas y rasterizada: en el PDF cada arista mide al menos 1 px y
# ennegrece la superficie. Lo rasterizado se guarda a 300 dpi.
plt.rcParams["savefig.dpi"] = 300
NIVELES = np.linspace(0.1, 0.9, 9)
r_umbral = np.linspace(1.0, R0_MAX, 200)
fig = plt.figure(figsize=(14, 4.4))
# Los dos paneles 3D juntos; separación aparte antes del mapa de error para que
# su etiqueta p no se encime con los ticks del panel central.
exterior = fig.add_gridspec(1, 2, width_ratios=[2.1, 1], wspace=0.14)
paneles_3d = exterior[0, 0].subgridspec(1, 2, wspace=0.12)
for k, (sup, titulo) in enumerate([(Z, "Exacta $z(R_0,p)$"), (G, f"Red $G$ con $N={N_vis}$")]):
    a = fig.add_subplot(paneles_3d[0, k], projection="3d")
    colores = LUZ.shade(sup, cmap=PALETA, norm=Normalize(0, 1), vert_exag=4, blend_mode="soft")
    a.plot_surface(R0, P, sup, facecolors=colores, rstride=1, cstride=1, shade=False,
                   linewidth=0, edgecolor="none", antialiased=False, rasterized=True)
    a.contour(R0, P, sup, levels=NIVELES, zdir="z", offset=PISO, cmap=PALETA,
              vmin=0, vmax=1, linewidths=1.0)
    a.plot(r_umbral, 1 - 1 / r_umbral, PISO, "k--", lw=1.0)
    a.view_init(**VISTA)
    a.set_zlim(PISO, 1)
    a.set_zticks([0, 0.5, 1])
    a.zaxis.set_ticks_position("lower")
    a.set_xlabel("$R_0$"); a.set_ylabel("$p$")
    a.set_box_aspect(None, zoom=1.08)
    a.set_title(titulo, pad=0)
a = fig.add_subplot(exterior[0, 1])
im = a.pcolormesh(R0, P, np.abs(G - Z), shading="auto", cmap="magma", rasterized=True)
r = np.linspace(1.0, R0_MAX, 200)
a.plot(r, 1 - 1 / r, "w--", lw=1.2, label="umbral $R_0(1-p)=1$")
a.set_xlabel("$R_0$"); a.set_ylabel("$p$"); a.set_title("$|z-G|$")
a.legend(loc="upper left", fontsize=8)
fig.colorbar(im, ax=a)
guardar_figura(fig, "sir_superficies")

# Figura 2: corte p = 0.3 (se ve el pico no diferenciable en R0 = 1/0.7)
fig = plt.figure(figsize=(5.4, 3.6))
r = np.linspace(R0_MIN, R0_MAX, 600)
Xc = np.c_[(r - R0_MIN) / (R0_MAX - R0_MIN), np.full_like(r, 0.3)]
plt.plot(r, tamano_final_sir(r, 0.3), "k", lw=2, label="exacta")
for N, est in [(8, ":"), (32, "--"), (512, "-")]:
    plt.plot(r, redes[N](Xc), est, label=f"$G$, $N={N}$")
plt.axvline(1 / 0.7, color="gray", lw=0.8)
plt.xlabel("$R_0$"); plt.ylabel("$z$"); plt.title("Corte en cobertura $p=0.3$")
plt.legend()
guardar_figura(fig, "sir_corte_p03")

# Figura 3: error vs N
fig = plt.figure(figsize=(5.2, 3.6))
plt.loglog(NEURONAS, errores, "o-")
plt.xlabel("número de neuronas $N$"); plt.ylabel(r"$\|z-G\|_\infty$ (malla fina)")
plt.grid(True, which="both", alpha=0.3)
guardar_figura(fig, "sir_error_vs_N")

if args.adam:
    for N in [32, 128, 512]:
        Ga = entrenar_adam(X[tr], y[tr], N)
        print(f"[Adam] N={N:4d}  error sup={np.max(np.abs(Ga(X) - y)):.4f}")
