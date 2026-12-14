"""Ejemplo 3: tamaño final SIR observado con ruido (encuesta serológica).

En cada punto (R0, p) de la malla de ajuste se "encuesta" a M personas: el dato es
Binomial(M, z(R0, p)) / M, cuyo promedio es exactamente z. La red se ajusta a los datos
ruidosos y se evalúa contra la z exacta en una malla fina.

Muestra que con pocos datos y muchas neuronas la red aproxima el ruido (sobreajuste):
el teorema garantiza que existe G cercana a z, no que el ajuste a datos ruidosos la encuentre.
Uso:  python src/scripts/ejemplo_sir_ruido.py
"""
import numpy as np

from comun import guardar_csv, guardar_figura, plt
from cybenko.funciones import R0_MAX, R0_MIN, malla, sir_en_cubo, tamano_final_sir
from cybenko.redes import RedCybenko

SEMILLA = 2026
M = 100                       # personas encuestadas por punto
NEURONAS = [8, 32, 128, 512, 1024]
ESCALA = 20.0

rng = np.random.default_rng(SEMILLA)
nf, nt = 128, 32              # malla fina de evaluación y malla (gruesa) de datos
_, _, X = malla(nf)
_, _, Xtr = malla(nt)
z_tr = sir_en_cubo(Xtr)
y_tr = rng.binomial(M, z_tr) / M          # datos ruidosos
z = sir_en_cubo(X)
print(f"Ruido de la encuesta: RMSE(datos - z) = {np.sqrt(np.mean((y_tr - z_tr) ** 2)):.4f}")

filas, err_ajuste, err_verdad = [], [], []
redes = {}
for N in NEURONAS:
    red = RedCybenko(N, escala=ESCALA, semilla=1).ajustar(Xtr, y_tr, lam=1e-8)
    e_aj = np.sqrt(np.mean((red(Xtr) - y_tr) ** 2))
    e_ve = np.sqrt(np.mean((red(X) - z) ** 2))
    e_sup = np.max(np.abs(red(X) - z))
    filas.append([N, round(e_aj, 4), round(e_ve, 4), round(e_sup, 4)])
    err_ajuste.append(e_aj); err_verdad.append(e_ve); redes[N] = red
    print(f"N={N:5d}  RMSE vs datos={e_aj:.4f}  RMSE vs z exacta={e_ve:.4f}  error sup={e_sup:.3f}")
guardar_csv(filas, "sir_ruido_error_vs_N", ["N", "rmse_datos", "rmse_verdad", "error_sup_verdad"])

fig = plt.figure(figsize=(5.4, 3.6))
plt.loglog(NEURONAS, err_ajuste, "o-", label="contra los datos ruidosos")
plt.loglog(NEURONAS, err_verdad, "s-", label="contra la $z$ exacta")
plt.xlabel("número de neuronas $N$"); plt.ylabel("RMSE")
plt.title(f"Encuesta de $M={M}$ personas, malla {nt}x{nt}")
plt.legend(); plt.grid(True, which="both", alpha=0.3)
guardar_figura(fig, "sir_ruido_error_vs_N")

# Corte p = 0.3: datos, verdad y dos redes
fig = plt.figure(figsize=(5.4, 3.6))
r = np.linspace(R0_MIN, R0_MAX, 600)
Xc = np.c_[(r - R0_MIN) / (R0_MAX - R0_MIN), np.full_like(r, 0.3)]
j = np.argmin(np.abs(np.unique(Xtr[:, 1]) - 0.3))
pc = np.unique(Xtr[:, 1])[j]
m = np.isclose(Xtr[:, 1], pc)
plt.plot(R0_MIN + (R0_MAX - R0_MIN) * Xtr[m, 0], y_tr[m], "k.", ms=5, label="datos de la encuesta")
plt.plot(r, tamano_final_sir(r, pc), "k", lw=2, label="exacta")
mejor = NEURONAS[int(np.argmin(err_verdad))]
for N, est in [(mejor, "-"), (NEURONAS[-1], "--")]:
    Xc[:, 1] = pc
    plt.plot(r, redes[N](Xc), est, label=f"$G$, $N={N}$")
plt.xlabel("$R_0$"); plt.ylabel("$z$"); plt.title(f"Corte en cobertura $p={pc:.2f}$")
plt.legend(fontsize=8)
guardar_figura(fig, "sir_ruido_corte")
