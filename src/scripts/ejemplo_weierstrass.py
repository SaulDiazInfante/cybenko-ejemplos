"""Ejemplo 4: función de Weierstrass W_{a,3}(x) = sum a^n cos(3^n pi x) en [0, 1].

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
NEURONAS = [8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096]
A_VIS, N_VIS = 0.5, (16, 128, 4096)
N_FINO = N_VIS[-1]  # la red más grande de los acercamientos
COLORES = {0.3: "#1b9e77", 0.5: "#3b4cc0", 0.7: "#d95f02"}

x_ev = (np.arange(2**16) + 0.5) / 2**16  # malla fina de evaluación (no incluye nodos)


def red_escalera(a, N):
    nodos = np.linspace(0.0, 1.0, N + 1)
    return RedEscalera(nodos, weierstrass(nodos, a), pendiente=40.0 * N)


def malla_ajuste(N):
    """Malla de ajuste para mínimos cuadrados: al menos 8 puntos por neurona."""
    return np.linspace(0.0, 1.0, max(8192, 8 * N) + 1)


def red_aleatoria(a, N, y_ev):
    x_aj = malla_ajuste(N)
    escalas = tuple(c * N for c in (0.25, 0.5, 1, 2, 4))
    red, _ = mejor_red(x_aj[:, None], weierstrass(x_aj, a), x_ev[::8, None], y_ev[::8], N,
                       escalas=escalas)
    return red


filas, errores, redes_vis = [], {}, {}
for a in VALORES_A:
    y_ev = weierstrass(x_ev, a)
    rango = y_ev.max() - y_ev.min()
    alfa = exponente_holder(a)
    e_esc, e_ale = [], []
    for N in NEURONAS:
        G_esc, G_ale = red_escalera(a, N), red_aleatoria(a, N, y_ev)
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
            ["a", "ab", "alfa", "tasa_escalera", "tasa_aleatoria", "error_N8", f"error_N{NEURONAS[-1]}"])

# Tabla para el manuscrito: \variable{output/weierstrass-tasas.tex} dentro de un
# entorno table. Reemplaza la tabla genérica que escribe guardar_csv.
lineas = [
    "% Generado por src/scripts/ejemplo_weierstrass.py; no editar a mano.",
    r"\begin{tabular}{cccccc}",
    r"\hline",
    r"$a$ & $3a$ & $\alpha$ & Pendiente & Pendiente & Error con \\",
    rf" & & (teórica) & escalera & mín.\ cuadrados & $N=\num{{8}}\to\num{{{NEURONAS[-1]}}}$ \\",
    r"\hline",
]
for a, ab, alfa, t_esc, t_ale, e8, e_ult in filas:
    nota = r"\,$^{*}$" if ab < 1 else ""
    lineas.append(
        rf"\num{{{a}}} & \num{{{ab}}} & \num{{{alfa:.2f}}}{nota} & \num{{{t_esc:.2f}}} & "
        rf"\num{{{t_ale:.2f}}} & \qty{{{100 * e8:.1f}}}{{\percent}} $\to$ "
        rf"\qty{{{100 * e_ult:.2f}}}{{\percent}} \\"
    )
lineas += [r"\hline", r"\end{tabular}", ""]
(RESULTADOS / "weierstrass-tasas.tex").write_text("\n".join(lineas), encoding="utf-8")

# Extrapolación: ¿cuántas neuronas harían falta para un error relativo EPS?
# Se ajusta e(N) ~ C N^(-p) a la red de mínimos cuadrados con N >= 32 (como la
# tabla) y se despeja N = (C/EPS)^(1/p). Como referencia teórica, el orden
# EPS^(-1/alfa) (número de neuronas ~ escala 1/N en la que W oscila menos que EPS).
EPS = 1e-3


def num_si(x):
    """Texto para siunitx (\\num): entero con 2 cifras significativas, o notación e si es grande."""
    if x < 1e5:
        return f"{float(f'{x:.2g}'):.0f}"
    m, e = f"{x:.1e}".split("e")
    return f"{m}e{int(e)}"


macros = ["% Generado por src/scripts/ejemplo_weierstrass.py; no editar a mano.",
          rf"\providecommand{{\EpsWeierstrass}}{{\num[print-unity-mantissa=false]{{{EPS:.0e}}}}}%"]
for letra, a in zip("ABC", VALORES_A):
    e_esc, e_ale, alfa = errores[a]
    pend, logC = np.polyfit(np.log(NEURONAS[2:]), np.log(e_ale[2:]), 1)
    N_ajuste = (np.exp(logC) / EPS) ** (1 / -pend)
    N_holder = EPS ** (-1 / alfa)
    print(f"a={a}: N(eps={EPS:g}) ajuste ~ {N_ajuste:.3g}, eps^(-1/alfa) ~ {N_holder:.3g}")
    macros += [rf"\providecommand{{\NeuronasAjuste{letra}}}{{\num{{{num_si(N_ajuste)}}}}}%",
               rf"\providecommand{{\NeuronasHolder{letra}}}{{\num{{{num_si(N_holder)}}}}}%"]
(RESULTADOS / "weierstrass-neuronas.tex").write_text("\n".join(macros) + "\n", encoding="utf-8")

# Figura 2 (proporción áurea): fila 1, W y redes en tres acercamientos sucesivos
# (cada panel marca la ventana del siguiente, como en indicate_inset_zoom); fila 2,
# error local |W - G_N| en escala log; fila 3, error uniforme contra N.
# Se guarda en dos anchos:
#   weierstrass.pdf        165.9 mm = ancho de texto de SahuarUS (carta, márgenes de 25 mm)
#   weierstrass-190mm.pdf  190 mm, respaldo para otros documentos o presentaciones
from matplotlib.lines import Line2D  # noqa: E402
from scipy.ndimage import maximum_filter1d  # noqa: E402

MM = 1 / 25.4
PHI = (1 + 5**0.5) / 2
ANCHOS_MM = {"weierstrass": 215.9 - 2 * 25, "weierstrass-190mm": 190}
VENTANAS = [(0.0, 1.0), (0.30, 0.40), (0.33, 0.34)]
PUNTOS = 8000
COLOR_N = {16: "#3b4cc0", 128: "#d62728", N_FINO: "#e6a100"}
GROSOR_N = {16: 1.3, 128: 1.0, N_FINO: 0.8}

plt.rcParams.update({"font.size": 7.5, "axes.titlesize": 8, "legend.fontsize": 7,
                     "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
                     "savefig.bbox": "standard"})  # tamaño exacto, sin recorte


def dibujar_figura(ancho_mm, nombre):
    ANCHO = ancho_mm * MM
    ALTO = ANCHO / PHI
    fig = plt.figure(figsize=(ANCHO, ALTO), layout="constrained")
    rejilla = fig.add_gridspec(5, 3, height_ratios=[1, 0.8, 0.2, 1.1, 0.2])  # filas 2 y 4: leyendas
    ejes_f = [fig.add_subplot(rejilla[0, k]) for k in range(3)]
    ejes_e = [fig.add_subplot(rejilla[1, k], sharex=ejes_f[k]) for k in range(3)]

    for k, (x0, x1) in enumerate(VENTANAS):
        x = np.linspace(x0, x1, PUNTOS)
        y = weierstrass(x, A_VIS)
        af, ae = ejes_f[k], ejes_e[k]
        # error local: máximo de |W - G| en ventanas móviles del 2 % del ancho del
        # panel, pero nunca más angostas que 2/N_FINO (la escala de la red más fina)
        ventana_max = int(max(0.02 * (x1 - x0), 2 / N_FINO) / (x[1] - x[0]))
        af.plot(x, y, color="0.15", lw=0.4, label=r"$W_{a,3}$")
        G_esc = redes_vis[N_FINO][0](x)
        af.plot(x, G_esc, color=COLOR_N[N_FINO], lw=0.8, ls=(0, (1.5, 1.5)), label=f"escalera, $N={N_FINO}$")
        for N in N_VIS:
            g = redes_vis[N][1](x[:, None])
            af.plot(x, g, color=COLOR_N[N], lw=GROSOR_N[N], label=f"mín. cuad., $N={N}$")
            ae.semilogy(x, maximum_filter1d(np.abs(y - g), ventana_max), color=COLOR_N[N], lw=0.8)
        ae.semilogy(x, maximum_filter1d(np.abs(y - G_esc), ventana_max), color=COLOR_N[N_FINO],
                    lw=0.8, ls=(0, (1.5, 1.5)))
        ae.set_ylim(3e-4, 1)
        ae.set_yticks([1e-3, 1e-2, 1e-1, 1])
        ae.set_xticks(np.linspace(x0, x1, 3))  # tres marcas: extremos y centro
        margen = 0.12 * (y.max() - y.min())
        af.set_xlim(x0, x1)
        af.set_ylim(y.min() - margen, y.max() + margen)  # las redes que se salen, se salen
        af.tick_params(labelbottom=False)
        ae.set_xlabel("$x$", labelpad=1)
        af.set_title(rf"$x\in[{x0:g},\,{x1:g}]$" + ("" if k == 0 else rf"  ($\times{1 / (x1 - x0):.0f}$)"))
    for k in range(2):  # rectángulo y conectores hacia el siguiente acercamiento
        ind = ejes_f[k].indicate_inset_zoom(ejes_f[k + 1], edgecolor="0.3", lw=0.6, alpha=1)
        for artista in [ind, *getattr(ind, "connectors", ())]:
            artista.set_in_layout(False)  # que los conectores no encojan los paneles
    ejes_f[0].set_ylabel(r"$W_{a,3}$ y $G_N$")
    ejes_e[0].set_ylabel(r"$|W_{a,3}-G_N|$ local")
    h, l = ejes_f[0].get_legend_handles_labels()
    orden = [0, 2, 3, 4, 1]  # W, redes de mínimos cuadrados por N, escalera al final
    ley_f = fig.add_subplot(rejilla[2, :]); ley_f.axis("off")
    ley_f.legend([h[i] for i in orden], [l[i] for i in orden], loc="center", ncol=3,
                 frameon=False, handlelength=1.8, columnspacing=1.5, labelspacing=0.3,
                 borderaxespad=0)

    a2 = fig.add_subplot(rejilla[3, :])
    Ns = np.array(NEURONAS)
    for a in VALORES_A:
        e_esc, e_ale, alfa = errores[a]
        c = COLORES[a]
        a2.loglog(Ns, e_ale, "o-", color=c, ms=3, lw=1, label=fr"$a={a}$, $\alpha={alfa:.2f}$")
        a2.loglog(Ns, e_esc, "s:", color=c, ms=2.5, lw=1, mfc="none")
        a2.loglog(Ns, e_ale[2] * (Ns / Ns[2]) ** (-alfa), "-", color=c, lw=3, alpha=0.18)
    # una sola leyenda: colores (valor de a) y luego estilos (método)
    h_a, l_a = a2.get_legend_handles_labels()
    h_m = [
        Line2D([], [], color="k", marker="o", ms=3, lw=1, label="mín. cuadrados"),
        Line2D([], [], color="k", ls=":", marker="s", ms=2.5, lw=1, mfc="none", label="escalera"),
        Line2D([], [], color="k", lw=3, alpha=0.18, label=r"pendiente $-\alpha$"),
    ]
    ley_e = fig.add_subplot(rejilla[4, :]); ley_e.axis("off")
    ley_e.legend(h_a + h_m, l_a + [h.get_label() for h in h_m], loc="center", ncol=3,
                 frameon=False, handlelength=1.8, columnspacing=1.5, labelspacing=0.3,
                 borderaxespad=0)
    a2.set_xlabel("número de neuronas $N$", labelpad=1); a2.set_ylabel("error sup. relativo")
    a2.set_xticks(Ns, [str(n) for n in Ns]); a2.minorticks_off()
    a2.grid(True, which="major", alpha=0.3)
    guardar_figura(fig, nombre)


for nombre, ancho_mm in ANCHOS_MM.items():
    dibujar_figura(ancho_mm, nombre)
