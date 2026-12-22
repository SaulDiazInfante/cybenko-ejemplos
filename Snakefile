# Reglas de showyourwork: qué script genera cada archivo.
# Las figuras y tablas se escriben en src/tex/figures y src/tex/output,
# y showyourwork las sube a Overleaf al terminar cada compilación en main.

FIG = "src/tex/figures/"
OUT = "src/tex/output/"


def figuras(*nombres):
    return [FIG + n + ext for n in nombres for ext in (".pdf", ".png")]


def tablas(*nombres):
    return [OUT + n + ext for n in nombres for ext in (".csv", ".tex")]


rule ejemplo_sir:
    input:
        "src/scripts/ejemplo_sir.py",
        "src/scripts/comun.py",
        "src/scripts/cybenko/funciones.py",
        "src/scripts/cybenko/redes.py",
    output:
        figuras("sir-superficies", "sir-corte-p03", "sir-error-vs-n"),
        tablas("sir-error-vs-n"),
    shell:
        "python src/scripts/ejemplo_sir.py"


rule ejemplo_fbm:
    input:
        "src/scripts/ejemplo_fbm.py",
        "src/scripts/comun.py",
        "src/scripts/cybenko/funciones.py",
        "src/scripts/cybenko/redes.py",
    output:
        figuras("fbm-superficies", "fbm-error-vs-n"),
        tablas("fbm-error-vs-n"),
    shell:
        "python src/scripts/ejemplo_fbm.py"


rule ejemplo_sir_ruido:
    input:
        "src/scripts/ejemplo_sir_ruido.py",
        "src/scripts/comun.py",
        "src/scripts/cybenko/funciones.py",
        "src/scripts/cybenko/redes.py",
    output:
        figuras("sir-ruido-error-vs-n", "sir-ruido-corte"),
        tablas("sir-ruido-error-vs-n"),
    shell:
        "python src/scripts/ejemplo_sir_ruido.py"


rule ejemplo_weierstrass:
    input:
        "src/scripts/ejemplo_weierstrass.py",
        "src/scripts/comun.py",
        "src/scripts/cybenko/funciones.py",
        "src/scripts/cybenko/redes.py",
    output:
        figuras("weierstrass"),
        tablas("weierstrass-tasas"),
        OUT + "weierstrass-neuronas.tex",
    shell:
        "python src/scripts/ejemplo_weierstrass.py"


rule linea_tiempo:
    input:
        "src/scripts/linea_tiempo.py",
        "src/scripts/comun.py",
    output:
        figuras("linea-tiempo"),
        OUT + "linea-tiempo-citas.tex",
    shell:
        "python src/scripts/linea_tiempo.py"


rule optimizacion_sombrero:
    input:
        "src/scripts/visualizar_optimizacion_sombrero.py",
    output:
        figuras("optimizacion-sombrero"),
        OUT + "sombrero-valores.tex",
    shell:
        "python src/scripts/visualizar_optimizacion_sombrero.py"


rule ciclo_entrenamiento:
    input:
        "src/scripts/ciclo_entrenamiento.py",
        "src/scripts/ciclo_entrenamiento.tex",
    output:
        [FIG + "ciclo-entrenamiento" + ext for ext in (".pdf", ".svg", ".eps", ".png")],
    shell:
        "python src/scripts/ciclo_entrenamiento.py"


# showyourwork resuelve todas las imágenes con la primera carpeta de
# \graphicspath (figures/). Los logos de la plantilla y las figuras hechas
# a mano (figuras/) se copian ahí para que el flujo las encuentre.
rule logo_plantilla:
    input:
        "src/tex/estilo/logos/{nombre}",
    output:
        FIG + "{nombre}",
    wildcard_constraints:
        nombre="[^/]+\\.(png|jpe?g|pdf)",
    shell:
        "cp {input} {output}"


rule figura_a_mano:
    input:
        "src/tex/figuras/{nombre}",
    output:
        FIG + "{nombre}",
    wildcard_constraints:
        nombre="[^/]+\\.(png|jpe?g|pdf|eps)",
    shell:
        "cp {input} {output}"


ruleorder: ejemplo_sir > ejemplo_fbm > ejemplo_sir_ruido > ejemplo_weierstrass > linea_tiempo > optimizacion_sombrero > ciclo_entrenamiento > logo_plantilla > figura_a_mano

