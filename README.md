# cybenko-ejemplos

Código de los ejemplos numéricos del artículo *El teorema de aproximación universal de
Cybenko* (revista SahuarUS, número especial).

Todas las redes tienen la forma del teorema de Cybenko: una capa oculta con activación sigmoide,

$$G(x)=\sum_{j=1}^{N}\alpha_j\,\sigma(w_j^\top x+\theta_j),\qquad x\in I_2=[0,1]^2 .$$

Los pesos internos $(w_j,\theta_j)$ se eligen al azar (sigmoides empinadas cuyo hiperplano
cruza el cuadrado) y los coeficientes $\alpha_j$ se obtienen por mínimos cuadrados. El error se
mide en norma del supremo sobre una malla más fina que la de ajuste.

## Ejemplos

| Script | Función objetivo | Qué ilustra |
|---|---|---|
| `ejemplos/ejemplo_fbm.py` | Superficie browniana fraccionaria (semilla fija), $H\in\{0.8,0.5,0.3\}$ | Función continua y **rugosa** (no diferenciable); más rugosidad exige más neuronas |
| `ejemplos/ejemplo_sir.py` | Tamaño final de una epidemia SIR con vacunación, $z(R_0,p)$ | **Modelo conocido** con solución exacta; no diferenciable sobre el umbral de inmunidad de rebaño $R_0(1-p)=1$, donde se concentra el error |
| `ejemplos/ejemplo_sir_ruido.py` | $z(R_0,p)$ observada con **ruido** de una encuesta serológica, $\mathrm{Binomial}(M,z)/M$ | Con datos ruidosos, más neuronas no siempre es mejor: **sobreajuste** |

El tamaño final resuelve $z=(1-p)\bigl(1-e^{-R_0 z}\bigr)$, cuya solución es
$z=(1-p)+W_0(-a e^{-a})/R_0$ con $a=R_0(1-p)$ si $a>1$, y $z=0$ si $a\le 1$
($W_0$: rama principal de la función W de Lambert).

## Uso

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python ejemplos/ejemplo_fbm.py
python ejemplos/ejemplo_sir.py
python ejemplos/ejemplo_sir_ruido.py
# Comparación con entrenamiento por gradiente (requiere torch):
python ejemplos/ejemplo_sir.py --adam
```

Las figuras se guardan en `figuras/` (PDF para Overleaf y PNG) y las tablas en `resultados/`.

## Estructura

```
cybenko/funciones.py   # funciones objetivo (fBm, tamaño final SIR) y mallas
cybenko/redes.py       # RedCybenko (rasgos aleatorios + mínimos cuadrados), entrenamiento con Adam
ejemplos/              # un script por ejemplo
figuras/  resultados/  # salidas
```

## Autores

David Peña (Universidad de Sonora), David González (Cinvestav) y Saúl Díaz Infante
(Universidad de Sonora).
