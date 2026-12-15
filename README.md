# cybenko-ejemplos

Código de los ejemplos numéricos y manuscrito del artículo *El teorema de aproximación universal de
Cybenko* (revista SahuarUS, número especial).

Todas las redes tienen la forma del teorema de Cybenko: una capa oculta con activación sigmoide,

$$G(x)=\sum_{j=1}^{N}\alpha_j\,\sigma(w_j^\top x+\theta_j),\qquad x\in I_2=[0,1]^2 .$$

Los pesos internos $(w_j,\theta_j)$ se eligen al azar (sigmoides empinadas cuyo hiperplano
cruza el cuadrado) y los coeficientes $\alpha_j$ se obtienen por mínimos cuadrados. El error se
mide en norma del supremo sobre una malla más fina que la de ajuste.

## Ejemplos

| Script | Función objetivo | Qué ilustra |
|---|---|---|
| `src/scripts/ejemplo_fbm.py` | Superficie browniana fraccionaria (semilla fija), $H\in\{0.8,0.5,0.3\}$ | Función continua y **rugosa** (no diferenciable); más rugosidad exige más neuronas |
| `src/scripts/ejemplo_sir.py` | Tamaño final de una epidemia SIR con vacunación, $z(R_0,p)$ | **Modelo conocido** con solución exacta; no diferenciable sobre el umbral de inmunidad de rebaño $R_0(1-p)=1$, donde se concentra el error |
| `src/scripts/ejemplo_sir_ruido.py` | $z(R_0,p)$ observada con **ruido** de una encuesta serológica, $\mathrm{Binomial}(M,z)/M$ | Con datos ruidosos, más neuronas no siempre es mejor: **sobreajuste** |
| `src/scripts/ejemplo_weierstrass.py` | Función de Weierstrass $W(x)=\sum a^n\cos(3^n\pi x)$, $a\in\{0.3,0.5,0.7\}$ | Continua y **no diferenciable en ningún punto**: una red shallow la aproxima, pero el error baja como $N^{-\alpha}$ ($\alpha$ = exponente de Hölder); se compara una red construida a mano (escalera de sigmoides) con mínimos cuadrados |

El tamaño final resuelve $z=(1-p)\bigl(1-e^{-R_0 z}\bigr)$, cuya solución es
$z=(1-p)+W_0(-a e^{-a})/R_0$ con $a=R_0(1-p)$ si $a>1$, y $z=0$ si $a\le 1$
($W_0$: rama principal de la función W de Lambert).

## Flujo de trabajo con Overleaf (showyourwork)

Este repositorio usa [showyourwork](https://show-your.work) para que el artículo y el código
estén siempre sincronizados. El texto se escribe en Overleaf; el código y las figuras, aquí.

```
Overleaf (equipo escribe .tex)  ──pull──►  src/tex/  ──tectonic──►  main.pdf (GitHub Actions)
src/scripts/*.py  ──Snakefile──►  src/tex/figures/, src/tex/output/  ──push──►  Overleaf
```

| Qué | Dónde se edita | Dirección |
|---|---|---|
| `main.tex`, `secciones/`, `estilo/`, `bibliografia/`, `borradores/`, `figuras/` | **Solo en Overleaf** | Overleaf → GitHub |
| Código (`src/scripts/`), `Snakefile`, `environment.yml` | **Solo aquí** | GitHub → Overleaf |
| `figures/` y `output/` en Overleaf | **Nadie** (se generan) | GitHub → Overleaf |

### Reglas para el equipo (Overleaf)

1. Escribir solo dentro de `secciones/`, `estilo/`, `bibliografia/`, `borradores/` o `figuras/`.
   Un archivo o carpeta **nuevo en la raíz** del proyecto no se sincroniza.
2. **No subir nada a `figures/` ni a `output/`**: showyourwork reemplaza esas carpetas completas
   en cada compilación. Las figuras hechas a mano van en `figuras/`.
3. No borrar `\usepackage{showyourwork}` de `main.tex` ni el archivo `showyourwork.sty`.
4. Una figura generada por código se incluye así (la `\label` y el `\script` van después del `\caption`):
   ```latex
   \begin{figure}[ht]
     \centering
     \includegraphics[width=\linewidth]{sir-superficies.pdf}
     \caption{...}
     \label{fig:sir-superficies}
     \script{ejemplo_sir.py}
   \end{figure}
   ```
5. Una tabla generada por código: `\variable{output/sir-error-vs-n.tex}`.

### Reglas para quien mantiene el código

- **Nunca editar localmente** los archivos que se traen de Overleaf (lista `pull` en
  `showyourwork.yml`); showyourwork se niega a sobrescribirlos y la sincronización se detiene.
- La sincronización ocurre solo al compilar en la rama `main`: en cada `git push` y a diario
  a las 07:00 (hora de Hermosillo) por GitHub Actions.
- Se requiere el secreto `OVERLEAF_TOKEN` (Overleaf → Account settings → Git integration).

## Uso local

```bash
conda create -n showyourwork -c conda-forge python=3.11 pip
conda activate showyourwork
pip install "git+https://github.com/showyourwork/showyourwork@b1c274b351852c21db3fc8bfff0132b330f7b1a8"
export OVERLEAF_TOKEN=...   # solo si se quiere sincronizar con Overleaf desde aquí
showyourwork build          # corre los scripts y compila main.pdf
```

Sin showyourwork, cada ejemplo se puede correr directo:

```bash
pip install -r requirements.txt
python src/scripts/ejemplo_fbm.py
python src/scripts/ejemplo_sir.py
python src/scripts/ejemplo_sir_ruido.py
python src/scripts/ejemplo_sir.py --adam   # comparación con Adam (requiere torch)
```

Las figuras (PDF y PNG a 300 dpi) se guardan en `src/tex/figures/` y las tablas (CSV y `.tex`)
en `src/tex/output/`.

## Estructura

```
showyourwork.yml          # configuración: proyecto de Overleaf, archivos pull/push
Snakefile                 # qué script genera cada figura y tabla
environment.yml           # entorno de conda con el que se ejecutan los scripts
src/scripts/cybenko/      # funciones objetivo (fBm, SIR) y RedCybenko
src/scripts/ejemplo_*.py  # un script por ejemplo
src/tex/                  # manuscrito (copia de Overleaf; no editar aquí)
```

## Autores

David Peña (Universidad de Sonora), David González (Cinvestav) y Saúl Díaz Infante
(Universidad de Sonora).
