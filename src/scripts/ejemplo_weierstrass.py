"""Ejemplo 4: función de Weierstrass W(x) = sum a^n cos(3^n pi x) en [0, 1].

Continua en todas partes y, si 3a >= 1, no diferenciable en ningún punto. Ilustra
dos propiedades de las redes de una capa oculta (shallow):
  - universalidad: aun así una red sigmoide la aproxima uniformemente (Cybenko);
  - costo: el error baja como N^(-alfa), con alfa = ln(1/a)/ln 3 el exponente de
    Hölder de W. Mientras más rugosa la función, más neuronas hacen falta.

Se comparan dos redes shallow sigmoides con N neuronas:
  escalera:  construida a mano con los valores de W en N+1 nodos (sin entrenar);
  aleatoria: rasgos aleatorios + mínimos cuadrados (como en los otros ejemplos).
Uso:  python src/scripts/ejemplo_weierstrass.py
"""
import numpy as np

from comun import RESULTADOS, guardar_csv, guardar_figura, plt
from cybenko.funciones import exponente_holder, weierstrass
from cybenko.redes import RedEscalera, mejor_red

VALORES_A = [0.3, 0.5, 0.7]
NEURONAS = [8, 16, 32, 64, 128, 256, 512, 1024]
A_VIS, N_VIS = 0.5, (16, 128)
COLORES = {0.3: "#1b9e77", 0.5: "#3b4cc0", 0.7: "#d95f02"}

x_ev = (np.arange(2**16) + 0.5) / 2**16  # malla fina de evaluación (no incluye nodos)
x_aj = np.linspace(0.0, 1.0, 8193)       # malla de ajuste para mínimos cuadrados


def red_escalera(a, N):
    nodos = np.linspace(0.0, 1.0, N + 1)
    return RedEscalera(nodos, weierstrass(nodos, a), pendiente=40.0 * N)


def red_aleatoria(a, N, y_aj, y_ev):
    escalas = tuple(c * N for c in (0.25, 0.5, 1, 2, 4))
    red, _ = mejor_red(x_aj[:, None], y_aj, x_ev[::8, None], y_ev[::8], N, escalas=escalas)
    return red


filas, errores, redes_vis = [], {}, {}
for a in VALORES_A:
    y_ev, y_aj = weierstrass(x_ev, a), weierstrass(x_aj, a)
    rango = y_ev.max() - y_ev.min()
    alfa = exponente_holder(a)
    e_esc, e_ale = [], []
    for N in NEURONAS:
        G_esc, G_ale = red_escalera(a, N), red_aleatoria(a, N, y_aj, y_ev)
        e_esc.append(np.max(np.abs(G_esc(x_ev) - y_ev)) / rango)
        e_ale.append(np.max(np.abs(G_ale(x_ev[:, None]) - y_ev)) / rango)
        if a == A_VIS and N in N_VIS:
            redes_vis[N] = (G_esc, G_ale)
    # pendiente en log-log, sin los dos N más pequeños (régimen preasintótico)
    p_esc = np.polyfit(np.log(NEURONAS[2:]), np.log(e_esc[2:]), 1)[0]
    p_ale = np.polyfit(np.log(NEURONAS[2:]), np.log(e_ale[2:]), 1)[0]
    errores[a] = (np.array(e_esc), np.array(e_ale), alfa)
    filas.append([a, round(3 * a, 1), round(alfa, 2), round(-p_esc, 2), round(-p_ale, 2),
                  round(e_ale[0], 3), round(e_ale[-1], 4)])
    print(f"a={a}  alfa={alfa:.2f}  tasa escalera={-p_esc:.2f}  tasa aleatoria={-p_ale:.2f}")
guardar_csv(filas, "weierstrass_tasas",
            ["a", "ab", "alfa", "tasa_escalera", "tasa_aleatoria", "error_N8", "error_N1024"])

# Tabla para el manuscrito: \variable{output/weierstrass-tasas.tex} dentro de un
# entorno table. Reemplaza la tabla genérica que escribe guardar_csv.
lineas = [
    "% Generado por src/scripts/ejemplo_weierstrass.py; no editar a mano.",
    r"\begin{tabular}{cccccc}",
    r"\hline",
    r"$a$ & $3a$ & $\alpha$ & Pendiente & Pendiente & Error con \\",
    r" & & (teórica) & escalera & mín.\ cuadrados & $N=\num{8}\to\num{1024}$ \\",
    r"\hline",
]
for a, ab, alfa, t_esc, t_ale, e8, e1024 in filas:
    nota = r"\,$^{*}$" if ab < 1 else ""
    lineas.append(
        rf"\num{{{a}}} & \num{{{ab}}} & \num{{{alfa:.2f}}}{nota} & \num{{{t_esc:.2f}}} & "
        rf"\num{{{t_ale:.2f}}} & \qty{{{100 * e8:.1f}}}{{\percent}} $\to$ "
        rf"\qty{{{100 * e1024:.2f}}}{{\percent}} \\"
    )
lineas += [r"\hline", r"\end{tabular}", ""]
(RESULTADOS / "weierstrass-tasas.tex").write_text("\n".join(lineas), encoding="utf-8")

# Figura: función y redes, acercamiento, y error contra N
fig = plt.figure(figsize=(14, 4))
rejilla = fig.add_gridspec(1, 3, width_ratios=[1.25, 1, 1.05], wspace=0.28)
y_vis = weierstrass(x_ev, A_VIS)

a0 = fig.add_subplot(rejilla[0, 0])
a0.plot(x_ev, y_vis, color="0.2", lw=0.5, label=f"$W(x)$, $a={A_VIS}$")
for N, c in zip(N_VIS, ("#3b4cc0", "#d62728")):
    a0.plot(x_ev, redes_vis[N][1](x_ev[:, None]), color=c, lw=1.2, label=f"$G$, $N={N}$")
a0.axvspan(0.30, 0.40, color="0.85", zorder=0)
a0.set_xlabel("$x$"); a0.legend(fontsize=9, loc="upper right")
a0.set_title("Weierstrass y red shallow (mín. cuadrados)")

m = (x_ev > 0.30) & (x_ev < 0.40)
a1 = fig.add_subplot(rejilla[0, 1])
a1.plot(x_ev[m], y_vis[m], color="0.2", lw=0.5, label="$W$")
G_esc, G_ale = redes_vis[N_VIS[1]]
a1.plot(x_ev[m], G_esc(x_ev[m]), color="#7570b3", lw=1.0, label=f"escalera, $N={N_VIS[1]}$")
a1.plot(x_ev[m], G_ale(x_ev[m, None]), color="#d62728", lw=1.2, label=f"mín. cuadrados, $N={N_VIS[1]}$")
a1.set_xlabel("$x$"); a1.legend(fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=1, frameon=False)
a1.set_title(r"Acercamiento: $x\in[0.30,\,0.40]$")

a2 = fig.add_subplot(rejilla[0, 2])
Ns = np.array(NEURONAS)
for a in VALORES_A:
    e_esc, e_ale, alfa = errores[a]
    c = COLORES[a]
    a2.loglog(Ns, e_ale, "o-", color=c, ms=4, label=fr"$a={a}$, $\alpha={alfa:.2f}$")
    a2.loglog(Ns, e_esc, "s:", color=c, ms=3, mfc="none")
    a2.loglog(Ns, e_ale[2] * (Ns / Ns[2]) ** (-alfa), "-", color=c, lw=3, alpha=0.18)
# Dos leyendas: color = valor de a (con su tasa) y estilo = método
from matplotlib.lines import Line2D  # noqa: E402
ley_a = a2.legend(fontsize=9, loc="lower left")
a2.add_artist(ley_a)
a2.legend(handles=[
    Line2D([], [], color="k", marker="o", ms=4, label="mín. cuadrados"),
    Line2D([], [], color="k", ls=":", marker="s", ms=3, mfc="none", label="escalera"),
    Line2D([], [], color="k", lw=3, alpha=0.18, label=r"pendiente $-\alpha$"),
], fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=1, frameon=False,
   handlelength=2.5, columnspacing=1.0)
a2.set_xlabel("número de neuronas $N$"); a2.set_ylabel("error sup. relativo")
a2.set_title(r"Error $\sim N^{-\alpha}$")
a2.grid(True, which="both", alpha=0.3)
guardar_figura(fig, "weierstrass")
