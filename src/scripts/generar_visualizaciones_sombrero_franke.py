"""Genera visualizaciones de aproximación por redes de Cybenko en R^2 -> R
para el Sombrero Mexicano y la Función de Franke.
"""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource, Normalize

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cybenko.funciones import malla
from cybenko.redes import mejor_red

# Configuración de malla
nf = 100
X1, X2, X = malla(nf)
tr = np.zeros((nf, nf), bool)
tr[::2, ::2] = True
tr = tr.ravel()

# -----------------------------------------------------------------------------
# 1. Sombrero Mexicano
# -----------------------------------------------------------------------------
def sombrero_mexicano(X, s=0.18):
    x, y = X[:, 0] - 0.5, X[:, 1] - 0.5
    r2 = (x**2 + y**2) / (s**2)
    return (1.0 - r2) * np.exp(-0.5 * r2)

y_sombrero = sombrero_mexicano(X)
Z_sombrero = y_sombrero.reshape(nf, nf)

redes_sombrero = {}
for N in [8, 64, 512]:
    red, e = mejor_red(X[tr], y_sombrero[tr], X, y_sombrero, N, escalas=(10, 20, 30, 40))
    redes_sombrero[N] = (red, e)
    print(f"[Sombrero] N={N:3d}  Error sup={e:.4f}")

# Figura Sombrero: 4 paneles 3D (Exacta, N=8, N=64, N=512) + 1 panel mapa de error
fig = plt.figure(figsize=(16, 3.8), layout="constrained")
gs = fig.add_gridspec(1, 5, width_ratios=[1, 1, 1, 1, 0.9])

luz = LightSource(azdeg=315, altdeg=45)
cmap_sombrero = plt.get_cmap("viridis")
vista = dict(elev=32, azim=-55)

# Panel 1: Exacta
ax0 = fig.add_subplot(gs[0, 0], projection="3d")
rgb = luz.shade(Z_sombrero, cmap=cmap_sombrero, vert_exag=1.5, blend_mode="soft")
ax0.plot_surface(X1, X2, Z_sombrero, facecolors=rgb, rstride=2, cstride=2, shade=False, linewidth=0.1, edgecolor=(0,0,0,0.2))
ax0.contour(X1, X2, Z_sombrero, levels=8, zdir="z", offset=-0.6, cmap=cmap_sombrero, linewidths=0.8)
ax0.view_init(**vista)
ax0.set_zlim(-0.6, 1.05)
ax0.set_title("Objetivo exacto $f(x,y)$\n(Sombrero Mexicano)", fontsize=10)
ax0.set_xlabel("$x_1$", labelpad=-2); ax0.set_ylabel("$x_2$", labelpad=-2)

# Paneles 2, 3, 4: Redes N=8, 64, 512
for idx, N in enumerate([8, 64, 512]):
    red, e = redes_sombrero[N]
    GN = red(X).reshape(nf, nf)
    ax = fig.add_subplot(gs[0, idx + 1], projection="3d")
    rgb_g = luz.shade(GN, cmap=cmap_sombrero, vert_exag=1.5, blend_mode="soft")
    ax.plot_surface(X1, X2, GN, facecolors=rgb_g, rstride=2, cstride=2, shade=False, linewidth=0.1, edgecolor=(0,0,0,0.2))
    ax.contour(X1, X2, GN, levels=8, zdir="z", offset=-0.6, cmap=cmap_sombrero, linewidths=0.8)
    ax.view_init(**vista)
    ax.set_zlim(-0.6, 1.05)
    ax.set_title(f"Red Cybenko ($N={N}$)\n$\\|f-G_N\\|_\\infty = {e:.3f}$", fontsize=10)
    ax.set_xlabel("$x_1$", labelpad=-2); ax.set_ylabel("$x_2$", labelpad=-2)

# Panel 5: Mapa de error |f - G_512|
ax_err = fig.add_subplot(gs[0, 4])
G512 = redes_sombrero[512][0](X).reshape(nf, nf)
err_map = np.abs(Z_sombrero - G512)
im = ax_err.pcolormesh(X1, X2, err_map, cmap="magma", shading="auto")
ax_err.set_title("Error $|f - G_{512}|$\n(Residual puntual)", fontsize=10)
ax_err.set_xlabel("$x_1$"); ax_err.set_ylabel("$x_2$")
ax_err.set_aspect("equal")
plt.colorbar(im, ax=ax_err, fraction=0.046, pad=0.04)

out_sombrero = Path("src/tex/figures/sombrero-superficies.png")
out_sombrero.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(out_sombrero, dpi=200)
plt.close(fig)
print(f"Guardado: {out_sombrero}")

# -----------------------------------------------------------------------------
# 2. Función de Franke
# -----------------------------------------------------------------------------
def franke(X):
    x, y = X[:, 0], X[:, 1]
    t1 = 0.75 * np.exp(-((9 * x - 2)**2 + (9 * y - 2)**2) / 4.0)
    t2 = 0.75 * np.exp(-((9 * x + 1)**2) / 49.0 - (9 * y + 1) / 10.0)
    t3 = 0.50 * np.exp(-((9 * x - 7)**2 + (9 * y - 3)**2) / 4.0)
    t4 = -0.20 * np.exp(-((9 * x - 4)**2 + (9 * y - 7)**2))
    return t1 + t2 + t3 + t4

y_franke = franke(X)
Z_franke = y_franke.reshape(nf, nf)

redes_franke = {}
for N in [16, 64, 512]:
    red, e = mejor_red(X[tr], y_franke[tr], X, y_franke, N, escalas=(10, 20, 30, 40))
    redes_franke[N] = (red, e)
    print(f"[Franke] N={N:3d}  Error sup={e:.4f}")

fig = plt.figure(figsize=(16, 3.8), layout="constrained")
gs = fig.add_gridspec(1, 5, width_ratios=[1, 1, 1, 1, 0.9])

cmap_franke = plt.get_cmap("plasma")
vista_franke = dict(elev=34, azim=-65)

# Panel 1: Exacta
ax0 = fig.add_subplot(gs[0, 0], projection="3d")
rgb = luz.shade(Z_franke, cmap=cmap_franke, vert_exag=1.2, blend_mode="soft")
ax0.plot_surface(X1, X2, Z_franke, facecolors=rgb, rstride=2, cstride=2, shade=False, linewidth=0.1, edgecolor=(0,0,0,0.2))
ax0.contour(X1, X2, Z_franke, levels=8, zdir="z", offset=-0.4, cmap=cmap_franke, linewidths=0.8)
ax0.view_init(**vista_franke)
ax0.set_zlim(-0.4, 1.3)
ax0.set_title("Objetivo exacto $f(x,y)$\n(Función de Franke)", fontsize=10)
ax0.set_xlabel("$x_1$", labelpad=-2); ax0.set_ylabel("$x_2$", labelpad=-2)

# Paneles 2, 3, 4: Redes N=16, 64, 512
for idx, N in enumerate([16, 64, 512]):
    red, e = redes_franke[N]
    GN = red(X).reshape(nf, nf)
    ax = fig.add_subplot(gs[0, idx + 1], projection="3d")
    rgb_g = luz.shade(GN, cmap=cmap_franke, vert_exag=1.2, blend_mode="soft")
    ax.plot_surface(X1, X2, GN, facecolors=rgb_g, rstride=2, cstride=2, shade=False, linewidth=0.1, edgecolor=(0,0,0,0.2))
    ax.contour(X1, X2, GN, levels=8, zdir="z", offset=-0.4, cmap=cmap_franke, linewidths=0.8)
    ax.view_init(**vista_franke)
    ax.set_zlim(-0.4, 1.3)
    ax.set_title(f"Red Cybenko ($N={N}$)\n$\\|f-G_N\\|_\\infty = {e:.3f}$", fontsize=10)
    ax.set_xlabel("$x_1$", labelpad=-2); ax.set_ylabel("$x_2$", labelpad=-2)

# Panel 5: Mapa de error |f - G_512|
ax_err = fig.add_subplot(gs[0, 4])
G512_f = redes_franke[512][0](X).reshape(nf, nf)
err_map_f = np.abs(Z_franke - G512_f)
im = ax_err.pcolormesh(X1, X2, err_map_f, cmap="magma", shading="auto")
ax_err.set_title("Error $|f - G_{512}|$\n(Residual puntual)", fontsize=10)
ax_err.set_xlabel("$x_1$"); ax_err.set_ylabel("$x_2$")
ax_err.set_aspect("equal")
plt.colorbar(im, ax=ax_err, fraction=0.046, pad=0.04)

out_franke = Path("src/tex/figures/franke-superficies.png")
fig.savefig(out_franke, dpi=200)
plt.close(fig)
print(f"Guardado: {out_franke}")
