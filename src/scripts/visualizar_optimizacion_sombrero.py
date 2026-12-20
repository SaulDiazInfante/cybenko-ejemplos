"""Visualización del Descenso de Gradiente y Optimización de la Función de Pérdida
para la aproximación de la función de Ricker mediante una red de Cybenko.

Muestra la evolución morfológica en R^2 -> R (Fila 1) y el Paisaje de Pérdida como
una Superficie 3D rigurosamente proyectada sobre la variedad PCA con barra de color
y dinámicas de convergencia (Fila 2).
"""
import sys
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource, Normalize
from matplotlib.cm import ScalarMappable
from matplotlib.patches import FancyArrowPatch
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402

# Fijar semillas para reproducibilidad estricta
torch.manual_seed(42)
np.random.seed(42)

# 1. Dominio y función objetivo (función de Ricker)
n = 60
g = np.linspace(0.0, 1.0, n)
X1, X2 = np.meshgrid(g, g, indexing="ij")
X_np = np.c_[X1.ravel(), X2.ravel()]

def sombrero(x, y, s=0.18):
    r2 = ((x - 0.5)**2 + (y - 0.5)**2) / (s**2)
    return (1.0 - r2) * np.exp(-0.5 * r2)

y_np = sombrero(X_np[:, 0], X_np[:, 1])
Z_exact = y_np.reshape(n, n)

X_t = torch.tensor(X_np, dtype=torch.float32)
y_t = torch.tensor(y_np, dtype=torch.float32).unsqueeze(1)

# 2. Modelo de Cybenko (1 capa oculta sigmoide)
N = 64
modelo = nn.Sequential(
    nn.Linear(2, N),
    nn.Sigmoid(),
    nn.Linear(N, 1, bias=False)
)

# Inicialización con direcciones angulares uniformes y escala de Cybenko
with torch.no_grad():
    w = torch.randn(N, 2)
    w = w / torch.norm(w, dim=1, keepdim=True) * 14.0
    c = torch.rand(N, 2)
    b = -torch.sum(w * c, dim=1)
    modelo[0].weight.copy_(w)
    modelo[0].bias.copy_(b)
    nn.init.normal_(modelo[2].weight, std=0.01)

def extraer_parametros():
    return torch.cat([p.data.view(-1) for p in modelo.parameters()])

def asignar_parametros(vec):
    idx = 0
    for p in modelo.parameters():
        numel = p.numel()
        p.data.copy_(vec[idx : idx + numel].view_as(p))
        idx += numel

# 3. Entrenamiento por Descenso de Gradiente (Adam) y captura de trayectoria
# Tasa con decaimiento coseno: con tasa fija Adam da picos de pérdida cuya época
# depende del redondeo (número de hilos, BLAS) y la figura no se reproduce.
opt = torch.optim.Adam(modelo.parameters(), lr=0.015)
epocas = 800
sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, epocas)

snapshots = {}
traj_params = []
traj_epochs = []
traj_losses = []
historial_loss = []
historial_norm_grad = []

for ep in range(epocas):
    opt.zero_grad()
    pred = modelo(X_t)
    loss = torch.mean((pred - y_t)**2)
    loss.backward()

    # Registro de norma del gradiente
    gnorm = 0.0
    for p in modelo.parameters():
        if p.grad is not None:
            gnorm += p.grad.data.norm(2).item()**2
    historial_norm_grad.append(np.sqrt(gnorm))

    # Captura de snapshots morfológicos en épocas clave
    if ep in [0, 80, 799]:
        with torch.no_grad():
            snapshots[ep] = modelo(X_t).view(n, n).cpu().numpy()

    # Muestreo de trayectoria de parámetros (cada época: curva densa para la oclusión)
    if True:
        traj_params.append(extraer_parametros().clone())
        traj_epochs.append(ep)
        traj_losses.append(loss.item())

    opt.step()
    sched.step()
    historial_loss.append(loss.item())

print(f"Pérdida inicial: {historial_loss[0]:.5f} -> Pérdida final: {historial_loss[-1]:.6f}")

# 4. Proyección PCA de la trayectoria de pesos en R^2
theta_star = traj_params[-1]
D = torch.stack([th - theta_star for th in traj_params])  # Matriz (K, P)
U, S, V = torch.linalg.svd(D, full_matrices=False)
v1, v2 = V[0], V[1]
var_explicada = (S[:2]**2).sum().item() / (S**2).sum().item()
print(f"Varianza explicada por las 2 direcciones principales: {var_explicada*100:.1f}%")

coords_traj = np.array([[torch.dot(d, v1).item(), torch.dot(d, v2).item()] for d in D])

# Pérdida estricta sobre la variedad 2D definida por los componentes principales
losses_on_manifold = []
with torch.no_grad():
    for u_val, v_val in coords_traj:
        th_proj = theta_star + u_val * v1 + v_val * v2
        asignar_parametros(th_proj)
        losses_on_manifold.append(torch.mean((modelo(X_t) - y_t)**2).item())

z_manifold = np.log10(np.maximum(np.array(losses_on_manifold), 1e-5))

# 5. Muestreo de la Superficie del Paisaje de Pérdida en el plano 2D (v1, v2)
pad_u = (coords_traj[:, 0].max() - coords_traj[:, 0].min()) * 0.18
pad_v = (coords_traj[:, 1].max() - coords_traj[:, 1].min()) * 0.28
u_min, u_max = coords_traj[:, 0].min() - pad_u, coords_traj[:, 0].max() + pad_u
v_min, v_max = coords_traj[:, 1].min() - pad_v, coords_traj[:, 1].max() + pad_v

grid_res = 70
u_vals = np.linspace(u_min, u_max, grid_res)
v_vals = np.linspace(v_min, v_max, grid_res)
U_grid, V_grid = np.meshgrid(u_vals, v_vals)
Loss_grid = np.zeros((grid_res, grid_res))

with torch.no_grad():
    for i in range(grid_res):
        for j in range(grid_res):
            th_uv = theta_star + u_vals[j] * v1 + v_vals[i] * v2
            asignar_parametros(th_uv)
            Loss_grid[i, j] = torch.mean((modelo(X_t) - y_t)**2).item()

# Restaurar estado óptimo final
asignar_parametros(theta_star)

# Valores Z en escala logarítmica (para visibilidad óptima del relieve)
Z_loss = np.log10(np.maximum(Loss_grid, 1e-5))


# --- Oclusión: Matplotlib 3D no oculta por partes una línea tras una superficie ---
def altura_superficie(u, v):
    """Interpolación bilineal de Z_loss; -inf fuera del dominio (no ocluye)."""
    u = np.asarray(u, float); v = np.asarray(v, float)
    fu = (u - u_min) / (u_max - u_min) * (grid_res - 1)
    fv = (v - v_min) / (v_max - v_min) * (grid_res - 1)
    dentro = (fu >= 0) & (fu <= grid_res - 1) & (fv >= 0) & (fv <= grid_res - 1)
    j0 = np.clip(np.floor(fu).astype(int), 0, grid_res - 2)
    i0 = np.clip(np.floor(fv).astype(int), 0, grid_res - 2)
    tu = np.clip(fu - j0, 0, 1); tv = np.clip(fv - i0, 0, 1)
    z = (Z_loss[i0, j0] * (1 - tu) * (1 - tv) + Z_loss[i0, j0 + 1] * tu * (1 - tv)
         + Z_loss[i0 + 1, j0] * (1 - tu) * tv + Z_loss[i0 + 1, j0 + 1] * tu * tv)
    return np.where(dentro, z, -np.inf)


def visibles(ax, u, v, z, tol=0.02, pasos=500):
    """True donde el punto (u, v, z) no queda tapado por la superficie.

    Lanza un rayo desde cada punto hacia la cámara (proyección ortográfica)
    y comprueba si en algún momento pasa por debajo del relieve.
    """
    elev, azim = np.radians(ax.elev), np.radians(ax.azim)
    aspecto = np.asarray(ax.get_box_aspect(), float)
    lims = [ax.get_xlim3d(), ax.get_ylim3d(), ax.get_zlim3d()]
    escala = np.array([aspecto[k] / (lims[k][1] - lims[k][0]) for k in range(3)])
    d_caja = np.array([np.cos(elev) * np.cos(azim), np.cos(elev) * np.sin(azim), np.sin(elev)])
    d = d_caja / escala                                   # dirección en coordenadas de datos
    ts = np.linspace(0, 2.0 * np.linalg.norm(aspecto), pasos)[1:]
    P = np.c_[u, v, z][:, None, :] + ts[None, :, None] * d[None, None, :]
    tol_z = tol * (lims[2][1] - lims[2][0])
    tapado = altura_superficie(P[..., 0], P[..., 1]) > P[..., 2] + tol_z
    return ~tapado.any(axis=1)


def trazar_ocluida(ax, u, v, z, estilo, estilo_oculto, label=None):
    """Dibuja la polilínea: tramos visibles con `estilo`, ocultos con `estilo_oculto`."""
    u, v, z = map(np.asarray, (u, v, z))
    vis = visibles(ax, u, v, z)
    cortes = np.flatnonzero(np.diff(vis.astype(int))) + 1
    inicio = 0
    for fin in list(cortes) + [len(u)]:
        sl = slice(inicio, min(fin + 1, len(u)))          # comparte el punto de unión
        if vis[inicio]:
            ax.plot(u[sl], v[sl], z[sl], label=label, **estilo)
            label = None
        else:
            ax.plot(u[sl], v[sl], z[sl], **estilo_oculto)
        inicio = fin
    return vis

# -----------------------------------------------------------------------------
# 6. Composición de la figura: 190 mm de ancho, proporción áurea, dos orientaciones
# -----------------------------------------------------------------------------
PHI = (1 + 5 ** 0.5) / 2
ANCHO_MM = 190.0
MM = 1 / 25.4

luz = LightSource(azdeg=315, altdeg=45)
cmap_surf = plt.get_cmap("viridis")
vista = dict(elev=32, azim=-55)
luz_loss = LightSource(azdeg=190, altdeg=40)
cmap_loss = plt.get_cmap("coolwarm_r")
# El sombreado se calcula sobre índices de malla: sin exageración vertical el relieve
# (≈4 décadas en 70 celdas) apenas cambia la luz y la superficie se ve plana.
rgb_loss = luz_loss.shade(Z_loss, cmap=cmap_loss, vert_exag=12.0, blend_mode="overlay",
                          fraction=0.9)
z_floor = Z_loss.min() - 0.75
idx_80 = traj_epochs.index(80)

estilo_rc = {
    "font.size": 6.5, "axes.titlesize": 7.5, "axes.titleweight": "bold",
    "axes.labelsize": 6.5, "xtick.labelsize": 5.8, "ytick.labelsize": 5.8,
    "legend.fontsize": 6.0, "legend.title_fontsize": 6.5,
    "xtick.major.pad": 1.5, "ytick.major.pad": 1.5,
    "savefig.bbox": "standard",
}


class Flecha3D(FancyArrowPatch):
    """Flecha 2D cuyos extremos se proyectan desde coordenadas 3D en cada dibujo."""
    def __init__(self, xs, ys, zs, **kw):
        super().__init__((0, 0), (0, 0), **kw)
        self._v3d = (xs, ys, zs)

    def do_3d_projection(self, renderer=None):
        x2, y2, z2 = proj3d.proj_transform(*self._v3d, self.axes.M)
        self.set_positions((x2[0], y2[0]), (x2[1], y2[1]))
        return np.min(z2)


def panel_funcion(ax, Z, titulo, zoom=0.9):
    """Superficie de la red (o del objetivo) en el dominio [0,1]^2."""
    rgb = luz.shade(Z, cmap=cmap_surf, vert_exag=1.5, blend_mode="soft")
    # Sin aristas y rasterizada: en el PDF cada arista se dibuja con al menos un píxel
    # de ancho y miles de ellas ennegrecen la superficie.
    ax.plot_surface(X1, X2, Z, facecolors=rgb, rstride=1, cstride=1, shade=False,
                    linewidth=0, edgecolor="none", antialiased=False, rasterized=True)
    ax.contour(X1, X2, Z, levels=8, zdir="z", offset=-0.6, cmap=cmap_surf, linewidths=0.5)
    ax.view_init(**vista)
    ax.set_zlim(-0.6, 1.05)
    ax.set_xticks([0, 0.5, 1]); ax.set_yticks([0, 0.5, 1]); ax.set_zticks([-0.5, 0, 0.5, 1])
    ax.tick_params(pad=-1)
    ax.set_box_aspect(None, zoom=zoom)
    ax.set_title(titulo, pad=2)
    ax.set_xlabel("$x_1$", labelpad=-7); ax.set_ylabel("$x_2$", labelpad=-7)


def panel_paisaje(ax, zoom):
    """Paisaje de pérdida sobre el plano PCA con la trayectoria apoyada en la superficie."""
    ax.computed_zorder = False      # orden explícito: suelo < superficie < trayectoria
    ax.set_proj_type("ortho")
    ax.set_box_aspect((1.45, 1.0, 0.8), zoom=zoom)
    ax.set_xlim(u_min, u_max); ax.set_ylim(v_min, v_max)
    ax.set_zlim(z_floor, Z_loss.max() + 0.2)

    # Ángulo de vista: el que deja ver más trayectoria (empates: cerca de 32°, -40°)
    mejor = None
    for elev_c in (25, 32, 40, 50):
        for azim_c in range(-180, 180, 10):
            ax.view_init(elev=elev_c, azim=azim_c)
            frac = visibles(ax, coords_traj[:, 0], coords_traj[:, 1], z_manifold).mean()
            clave = (round(frac, 3), -abs(elev_c - 32) - abs(azim_c + 40))
            if mejor is None or clave > mejor[3]:
                mejor = (frac, elev_c, azim_c, clave)
    print(f"Vista elegida: elev={mejor[1]}, azim={mejor[2]} ({mejor[0]*100:.0f}% visible)")
    ax.view_init(elev=mejor[1], azim=mejor[2])

    # Suelo: curvas de nivel, sombra de la trayectoria y marcadores
    ax.contour(U_grid, V_grid, Z_loss, levels=14, zdir="z", offset=z_floor,
               cmap="coolwarm_r", linewidths=0.5, alpha=0.70, zorder=0)
    ax.plot(coords_traj[:, 0], coords_traj[:, 1], np.full(len(coords_traj), z_floor),
            color="crimson", lw=1.0, linestyle="--", zorder=1, label="Proyección en el suelo")
    for k, col, mk, s_ in [(0, "lime", "o", 12), (idx_80, "cyan", "s", 12), (-1, "gold", "*", 30)]:
        ax.scatter([coords_traj[k, 0]], [coords_traj[k, 1]], [z_floor], color=col, marker=mk,
                   s=s_, edgecolor="black", linewidths=0.4, zorder=1)

    # Sin aristas y rasterizada (ver panel_funcion); malla gris tenue cada 7 nodos para
    # que se lea la curvatura del valle.
    ax.plot_surface(U_grid, V_grid, Z_loss, facecolors=rgb_loss, rstride=1, cstride=1,
                    shade=False, linewidth=0, edgecolor="none", antialiased=False,
                    rasterized=True, zorder=2)
    for k in range(0, grid_res, 7):
        for uu, vv, zz in ((U_grid[k], V_grid[k], Z_loss[k]), (U_grid[:, k], V_grid[:, k], Z_loss[:, k])):
            trazar_ocluida(ax, uu, vv, zz, dict(color="0.25", lw=0.3, alpha=0.55, zorder=2.5),
                           dict(lw=0, alpha=0))

    # Trayectoria SOBRE la variedad: tramos visibles sólidos, tramos tras el relieve tenues
    trazar_ocluida(ax, coords_traj[:, 0], coords_traj[:, 1], z_manifold,
                   dict(color="black", lw=0.9, zorder=5),
                   dict(color="black", lw=0.6, linestyle=(0, (2, 2)), alpha=0.35, zorder=3),
                   label="Trayectoria")

    # Puntas de flecha equiespaciadas en longitud de arco (medida en la caja 3D)
    lims_c = [ax.get_xlim3d(), ax.get_ylim3d(), ax.get_zlim3d()]
    asp_c = np.asarray(ax.get_box_aspect(), float)
    P = np.c_[coords_traj[:, 0], coords_traj[:, 1], z_manifold]
    P = (P - [l[0] for l in lims_c]) / [l[1] - l[0] for l in lims_c] * asp_c
    arco = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    vis_traj = visibles(ax, coords_traj[:, 0], coords_traj[:, 1], z_manifold)
    for frac in (0.12, 0.30, 0.48, 0.66):
        i = int(np.searchsorted(arco, frac * arco[-1]))
        j = min(int(np.searchsorted(arco, arco[i] + 0.012 * arco[-1])), len(arco) - 1)
        if j > i and vis_traj[i] and vis_traj[j]:
            ax.add_artist(Flecha3D(coords_traj[[i, j], 0], coords_traj[[i, j], 1], z_manifold[[i, j]],
                                   arrowstyle="-|>", mutation_scale=8, color="black", lw=0.7, zorder=7))

    # Líneas verticales guía; se ocultan donde el relieve las tapa
    for k, col in [(0, "lime"), (idx_80, "cyan"), (-1, "gold")]:
        zz = np.linspace(z_floor, z_manifold[k], 80)
        trazar_ocluida(ax, np.full(80, coords_traj[k, 0]), np.full(80, coords_traj[k, 1]), zz,
                       dict(color=col, linestyle=":", lw=0.8, alpha=0.9, zorder=4),
                       dict(color=col, linestyle=":", lw=0.6, alpha=0.25, zorder=3))

    # Marcadores sobre la superficie: opacos si se ven, translúcidos si quedan tapados
    for k, col, mk, s_, lab in [
        (0, "lime", "o", 28, r"$\boldsymbol{\theta}_0$ (Ép. 0)"),
        (idx_80, "cyan", "s", 24, r"$\boldsymbol{\theta}_{80}$ (Ép. 80)"),
        (-1, "gold", "*", 60, r"$\boldsymbol{\theta}^*$ (Ép. 800)"),
    ]:
        se_ve = visibles(ax, [coords_traj[k, 0]], [coords_traj[k, 1]], [z_manifold[k]])[0]
        ax.scatter([coords_traj[k, 0]], [coords_traj[k, 1]], [z_manifold[k]], color=col,
                   edgecolor="black", linewidths=0.5, marker=mk, s=s_,
                   alpha=1.0 if se_ve else 0.4, zorder=6 if se_ve else 3, label=lab)

    ax.tick_params(pad=-1)
    ax.set_xlabel(r"Dirección PCA $\mathbf{v}_1$", labelpad=-4)
    ax.set_ylabel(r"Dirección PCA $\mathbf{v}_2$", labelpad=-4)
    ax.set_zlabel(r"$\log_{10} \Lambda(\boldsymbol{\theta})$", labelpad=-4)
    ax.set_title(f"Paisaje de pérdida sobre el plano PCA ({var_explicada*100:.1f}% de la varianza)",
                 pad=6)


def panel_dinamica(ax):
    """Pérdida (escala log) y norma del gradiente frente a las épocas."""
    l1 = ax.semilogy(range(epocas), historial_loss, color="royalblue", lw=1.1,
                     label=r"$\Lambda$ (MSE)")
    ax.set_xlabel("Épocas de entrenamiento ($t$)")
    ax.set_ylabel(r"Pérdida $\Lambda$ (escala log)", color="royalblue")
    ax.tick_params(axis="y", labelcolor="royalblue")
    ax.grid(True, which="major", linestyle=":", alpha=0.4, lw=0.5)
    for x_ep, txt, col, lc in [(0, "Ép. 0", "green", "lime"), (80, "Ép. 80", "darkcyan", "cyan"),
                               (799, "Ép. 800", "goldenrod", "gold")]:
        ax.axvline(x_ep, color=lc, linestyle="--", lw=0.8, alpha=0.8)
        ax.text(x_ep + 12 if x_ep < 700 else x_ep - 12, 3e-3, txt, rotation=90, fontsize=5.5,
                color=col, fontweight="bold", ha="left" if x_ep < 700 else "right", va="center")
    ax_g = ax.twinx()
    l2 = ax_g.plot(range(epocas), historial_norm_grad, color="darkorange", lw=0.8, alpha=0.75,
                   label=r"$\|\nabla_{\boldsymbol{\theta}}\Lambda\|$")
    ax_g.set_ylabel(r"$\|\nabla_{\boldsymbol{\theta}}\Lambda\|$", color="darkorange")
    ax_g.tick_params(axis="y", labelcolor="darkorange")
    ax.legend(l1 + l2, [l.get_label() for l in l1 + l2], loc="upper right", framealpha=0.9, handlelength=1.5)
    ax.set_title("Dinámica de aprendizaje")


def panel_leyenda_barra(fig, sub_ley, ax_land, ncol, shrink=0.85):
    """Leyenda del paisaje y barra de color horizontal, fuera del panel 3D."""
    ax_ley = fig.add_subplot(sub_ley)
    ax_ley.axis("off")
    manijas, etiquetas = ax_land.get_legend_handles_labels()
    ax_ley.legend(manijas, etiquetas, loc="center", ncol=ncol, frameon=True, framealpha=0.92,
                  columnspacing=1.0, handletextpad=0.4, title="Paisaje de pérdida")
    sm = ScalarMappable(norm=Normalize(vmin=Z_loss.min(), vmax=Z_loss.max()), cmap=cmap_loss)
    cbar = fig.colorbar(sm, ax=ax_ley, location="bottom", shrink=shrink, aspect=22,
                        fraction=0.12, pad=0.02)
    cbar.set_label(r"$\log_{10}\Lambda(\boldsymbol{\theta})$", labelpad=1)
    cbar.ax.tick_params(labelsize=5.5, length=2)


titulos_ep = [
    (Z_exact, "Objetivo $f(x_1,x_2)$\n(función de Ricker)"),
    (snapshots[0], "Época 0\n" + rf"$\Lambda = {historial_loss[0]:.3f}$"),
    (snapshots[80], "Época 80\n" + rf"$\Lambda = {historial_loss[80]:.4f}$"),
    (snapshots[799], "Época 800\n" + rf"$\Lambda = {historial_loss[-1]:.5f}$"),
]


def figura(orientacion, out_path):
    ancho = ANCHO_MM * MM
    alto = ancho / PHI if orientacion == "horizontal" else ancho * PHI
    with plt.rc_context(estilo_rc):
        fig = plt.figure(figsize=(ancho, alto), layout="constrained")
        fig.get_layout_engine().set(w_pad=0.01, h_pad=0.01, wspace=0.0, hspace=0.0)
        if orientacion == "horizontal":
            # Fila superior: 4 superficies; fila inferior: paisaje 70 % | dinámica + leyenda 30 %
            gs = fig.add_gridspec(2, 4, height_ratios=[1.0, 2.2])
            sub_f = [gs[0, c] for c in range(4)]
            gs_inf = gs[1, :].subgridspec(1, 2, width_ratios=[7, 3])
            sub_land = gs_inf[0]
            gs_der = gs_inf[1].subgridspec(2, 1, height_ratios=[5.0, 2.6])
            sub_din, sub_ley = gs_der[0], gs_der[1]
            ncol_ley, zoom, zoom_f = 2, 0.9, 0.85
        else:
            # Vertical: 2x2 superficies; paisaje a todo lo ancho; dinámica | leyenda + barra
            gs = fig.add_gridspec(3, 1, height_ratios=[1.95, 2.7, 1.1])
            gs_sup = gs[0].subgridspec(2, 2, hspace=0.0, wspace=0.0)
            sub_f = [gs_sup[i, j] for i in range(2) for j in range(2)]
            sub_land = gs[1]
            gs_inf = gs[2].subgridspec(1, 2, width_ratios=[6, 4])
            sub_din = gs_inf[0]
            sub_ley = gs_inf[1]
            ncol_ley, zoom, zoom_f = 1, 1.0, 0.98
            fig.get_layout_engine().set(hspace=0.03)

        for sub, (Z, tit) in zip(sub_f, titulos_ep):
            panel_funcion(fig.add_subplot(sub, projection="3d"), Z, tit, zoom_f)
        ax_land = fig.add_subplot(sub_land, projection="3d")
        panel_paisaje(ax_land, zoom)
        panel_dinamica(fig.add_subplot(sub_din))
        panel_leyenda_barra(fig, sub_ley, ax_land, ncol_ley, 0.85 if ncol_ley == 2 else 0.6)

        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path.with_suffix(".pdf"), dpi=300)
        fig.savefig(out_path.with_suffix(".png"), dpi=300)
        plt.close(fig)
    print(f"Figura generada: {out_path} ({ANCHO_MM:.0f} x {alto/MM:.0f} mm)")


# Figura del manuscrito: versión horizontal (190 mm, proporción áurea).
# figura("vertical", ...) da la versión con el lado largo en la vertical.
figura("horizontal", paths.figures / "optimizacion-sombrero")

# Valores que cita el texto (no editar los números a mano en el manuscrito)
n_param = sum(p.numel() for p in modelo.parameters())
macros = [
    "% Generado por src/scripts/visualizar_optimizacion_sombrero.py; no editar a mano.",
    rf"\providecommand{{\SombreroParametros}}{{\num{{{n_param}}}}}%",
    rf"\providecommand{{\SombreroPerdidaInicial}}{{\num{{{historial_loss[0]:.3f}}}}}%",
    rf"\providecommand{{\SombreroPerdidaOchenta}}{{\num{{{historial_loss[80]:.4f}}}}}%",
    rf"\providecommand{{\SombreroPerdidaFinal}}{{\num{{{historial_loss[-1]:.1e}}}}}%",
    rf"\providecommand{{\SombreroVarianzaPCA}}{{\qty{{{var_explicada*100:.1f}}}{{\percent}}}}%",
]
paths.output.mkdir(parents=True, exist_ok=True)
(paths.output / "sombrero-valores.tex").write_text("\n".join(macros) + "\n", encoding="utf-8")
