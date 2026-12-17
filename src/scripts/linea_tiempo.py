r"""Línea de tiempo vertical: aprendizaje automático y teoría de aproximación.

Una fila por obra, en orden cronológico (el eje no es lineal en el tiempo).
Izquierda: la práctica (modelos, entrenamiento, arquitecturas).
Derecha: la teoría de aproximación (teoremas tipo Cybenko, tasas), libros y revisiones.
Ancho de texto de SahuarUS (165.9 mm).

Figura de la introducción (fig:linea-tiempo). Uso:
    python src/scripts/linea_tiempo.py  ->  src/tex/figures/linea-tiempo.{pdf,png}
                                            src/tex/output/linea-tiempo-citas.tex

Los marcadores de la lista de referencias ([n]) no se dibujan en la imagen: la
bibliografía se ordena alfabéticamente (IEEEtranS) y los números cambian al agregar
referencias. El script mide dónde termina el nombre de cada entrada y escribe en
output/ una capa de LaTeX (entorno picture) con un \cite{} en esa posición; el
manuscrito la pone sobre la imagen justo después del \includegraphics.
"""
from comun import RESULTADOS, guardar_figura, plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

MM = 1 / 25.4
ANCHO = 165.9 * MM

# (año, autores, qué aportó, tipo, claves BibTeX). La práctica va a la izquierda; lo demás,
# a la derecha. Las claves dan el marcador [n] de la lista de referencias (ver citas_tex).
HITOS = [
    (1943, "McCulloch y Pitts", "modelo lógico de la neurona", "practica", "McCulloch1943"),
    (1958, "Rosenblatt", "perceptrón: una capa que aprende sus pesos", "practica", "Rosenblatt1958"),
    (1986, "Rumelhart, Hinton y Williams", "retropropagación del error", "practica", "Rumelhart1986"),
    (1989, "Cybenko", "aproximación universal con sigmoides", "cybenko", "Cybenko1989"),
    (1989, "Hornik, Stinchcombe y White", "las redes de una capa son aproximadores universales", "teorema", "Hornik1989"),
    (1989, "Funahashi", "realización aproximada de funciones continuas", "teorema", "Funahashi1989"),
    (1991, "Hornik", "aproximación en $L^p(\\mu)$", "teorema", "Hornik1991"),
    (1993, "Leshno, Lin, Pinkus y Schocken", "basta que $\\sigma$ no sea un polinomio", "teorema", "Leshno1993"),
    (1993, "Barron", "tasa $N^{-1/2}$ independiente de la dimensión", "tasa", "Barron1993"),
    (1995, "Chen y Chen", "aproximación de operadores no lineales", "teorema", "Chen1995"),
    (1996, "Mhaskar", "del orden de $\\varepsilon^{-n/r}$ neuronas", "tasa", "Mhaskar1996"),
    (1999, "Pinkus", "revisión en Acta Numerica", "libro", "Pinkus1999"),
    (2012, "Krizhevsky, Sutskever y Hinton", "red convolucional en GPU gana ImageNet", "practica", "Krizhevsky2012"),
    (2016, "Eldan y Shamir; Telgarsky", "ventaja de la profundidad", "tasa", "Eldan2016,Telgarsky2016"),
    (2017, "Vaswani et al.", "transformer: solo mecanismos de atención", "practica", "Vaswani2017"),
    (2017, "Yarotsky", "cotas de error para redes ReLU profundas", "tasa", "Yarotsky2017"),
    (2017, "Lu et al.; Hanin y Sellke", "redes ReLU de ancho acotado", "teorema", "Lu2017,Hanin2017"),
    (2018, "Petersen y Voigtlaender", "tasas óptimas para funciones suaves por pedazos", "tasa", "Petersen2018"),
    (2020, "Kidger y Lyons", "redes profundas y angostas", "teorema", "Kidger2020"),
    (2021, "Park et al.", "ancho mínimo para aproximación universal", "teorema", "Park2021"),
    (2021, "Lu et al.", "DeepONet: aprende operadores", "practica", "Lu2021"),
    (2021, "DeVore, Hanin y Petrova", "revisión en Acta Numerica", "libro", "DeVore2021"),
    (2021, "Elbrächter et al.", "teoría de aproximación de redes profundas", "libro", "Elbrachter2021"),
    (2022, "Shen, Yang y Zhang", "tasa óptima vía el módulo de continuidad", "tasa", "Shen2022"),
    (2022, "Grohs y Kutyniok (eds.)", "libro, Cambridge University Press", "libro", "Grohs2022"),
    (2023, "Jentzen, Kuckuck y von Wurstemberger", "libro de acceso libre (arXiv)", "libro", "Jentzen2023"),
    (2024, "Bishop y Bishop", "libro, Springer", "libro", "Bishop2024"),
    (2024, "Petersen y Zech", "libro de acceso libre (arXiv)", "libro", "Petersen2024"),
    (2024, "Augustine", "revisión de los teoremas de aproximación", "libro", "Augustine2024"),
    (2025, "Spiliopoulos, Sowers y Sirignano", "libro, AMS (GSM 252)", "libro", "Spiliopoulos2025"),
]

COLORES = {
    "practica": "#7a7a7a",
    "cybenko": "#0b3d91",
    "teorema": "#1f5fa8",
    "tasa": "#d0571b",
    "libro": "#2a8c4a",
}
NOMBRES = {
    "practica": "práctica: modelos y arquitecturas",
    "teorema": "teoremas de aproximación universal",
    "tasa": "tasas de aproximación y profundidad",
    "libro": "libros y revisiones",
}
# Etapas: (primera fila, última fila, nombre)
ETAPAS = [
    (0, 2, "Orígenes"),
    (3, 11, "Teoremas de aproximación universal"),
    (12, 29, "Aprendizaje profundo"),
]

FILA = 5.4 * MM  # alto de cada fila
X_EJE = 0.40     # posición del eje (fracción del ancho)


def main():
    plt.rcParams.update({"font.family": "DejaVu Sans",
                         "savefig.bbox": "standard",  # tamaño exacto, sin recorte
                         "mathtext.fontset": "dejavusans"})
    n = len(HITOS)
    alto = n * FILA + 16 * MM
    fig = plt.figure(figsize=(ANCHO, alto))
    abajo = 16 * MM / alto
    arriba = 1 - 2 * MM / alto
    ax = fig.add_axes([0.0, abajo, 1.0, arriba - abajo])
    ax.set_xlim(0, 1)
    ax.set_ylim(n - 0.4, -0.6)
    ax.axis("off")

    # Franjas de las etapas y su nombre.
    for k, (i0, i1, nombre) in enumerate(ETAPAS):
        ax.add_patch(Rectangle((0, i0 - 0.5), 1, i1 - i0 + 1,
                               color="0.94" if k % 2 == 0 else "white", zorder=0, lw=0))
        ax.text(0.995, i0 - 0.35, nombre, fontsize=6.5, style="italic", color="0.45",
                va="top", ha="right")

    # Eje vertical, con un corte entre 1999 y 2012.
    ax.plot([X_EJE, X_EJE], [-0.5, 11.25], color="0.2", lw=1.0, zorder=1)
    ax.plot([X_EJE, X_EJE], [11.75, n - 0.5], color="0.2", lw=1.0, zorder=1)
    for y in (11.25, 11.75):
        ax.plot([X_EJE - 0.008, X_EJE + 0.008], [y + 0.08, y - 0.08], color="0.2", lw=0.9)

    anio_previo = None
    nombres = []
    for i, (anio, autores, aporte, tipo, claves) in enumerate(HITOS):
        color = COLORES[tipo]
        ax.plot(X_EJE, i, "o", ms=4.5, color=color, mec="white", mew=0.6, zorder=3)
        if anio != anio_previo:
            ax.text(X_EJE + (0.012 if tipo == "practica" else -0.012), i, str(anio),
                    fontsize=6.5, ha="left" if tipo == "practica" else "right",
                    va="center", color="0.2", fontweight="bold")
        anio_previo = anio
        izquierda = tipo == "practica"
        x = X_EJE - 0.06 if izquierda else X_EJE + 0.06
        ax.plot([X_EJE, x], [i, i], color=color, lw=0.6, zorder=1)
        peso = "bold" if tipo == "cybenko" else "normal"
        t = ax.text(x + (-0.008 if izquierda else 0.008), i,
                autores,
                fontsize=6.6, fontweight="bold", color=color,
                ha="right" if izquierda else "left", va="bottom")
        nombres.append((t, claves, izquierda))
        ax.text(x + (-0.008 if izquierda else 0.008), i + 0.04, aporte,
                fontsize=6.0, color="0.2", fontweight=peso,
                ha="right" if izquierda else "left", va="top")

    marcas = [Line2D([], [], marker="o", ls="", color=COLORES[t], ms=5, label=NOMBRES[t])
              for t in NOMBRES]
    fig.legend(handles=marcas, loc="lower center", ncol=2, fontsize=6.5, frameon=False,
               bbox_to_anchor=(0.5, 2 * MM / alto))

    citas_tex(fig, nombres, alto)
    guardar_figura(fig, "linea_tiempo")


def citas_tex(fig, nombres, alto):
    """Escribe output/linea-tiempo-citas.tex: un \\cite{} junto al nombre de cada entrada.

    Las coordenadas se miden en mm desde la esquina inferior derecha de la figura,
    que es donde queda el punto de referencia de LaTeX después del \\includegraphics
    (la figura se incluye con width=\\linewidth = 165.9 mm, su tamaño real).
    """
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    ancho_mm, alto_mm = ANCHO / MM, alto / MM
    lineas = [
        "% Generado por src/scripts/linea_tiempo.py; no editar a mano.",
        "% Marcadores [n] de la figura fig:linea-tiempo, sobre la imagen.",
        r"\begingroup\setlength{\unitlength}{1mm}%",
        r"\begin{picture}(0,0)%",
    ]
    for texto, claves, izquierda in nombres:
        caja = texto.get_window_extent(rend).transformed(fig.transFigure.inverted())
        y = (caja.y0 + caja.y1) / 2 * alto_mm
        if izquierda:  # práctica: el marcador va a la izquierda del nombre
            x, lado = caja.x0 * ancho_mm - 1.0, "r"
        else:
            x, lado = caja.x1 * ancho_mm + 1.0, "l"
        lineas.append(
            rf"\put({x - ancho_mm:.2f},{y:.2f}){{\makebox(0,0)[{lado}]"
            rf"{{\fontsize{{6.5}}{{7}}\selectfont\cite{{{claves}}}}}}}%"
        )
    lineas += [r"\end{picture}%", r"\endgroup", ""]
    RESULTADOS.mkdir(parents=True, exist_ok=True)
    (RESULTADOS / "linea-tiempo-citas.tex").write_text("\n".join(lineas), encoding="utf-8")


if __name__ == "__main__":
    main()
