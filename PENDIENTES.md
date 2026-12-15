# Pendientes — manuscrito Cybenko (SahuarUS)

Estado al 14-dic-2026 (cierre de la revista: 15-ene-2027).

## Cómo retomar

```bash
cd ~/Desktop/2026/2026_q4/30_investigacion/2026-12-14_ms_cybenko-ejemplos
git pull                      # el CI hace commits "[showyourwork] overleaf sync"
gh run list --limit 3         # ver el último build
```

- El texto se edita **solo en Overleaf**; el código, aquí. No editar `src/tex/` localmente.
- PDF compilado: rama `main-pdf` (se regenera en cada push y a diario a las 07:00).
- Para forzar una sincronización: `gh workflow run build.yml --ref main`.
- No escribir la marca de "saltar CI" en los mensajes de commit: GitHub no compila ese commit.

## Hecho hoy

- Migración a showyourwork (Overleaf ↔ GitHub); repo `Numero-especial-para-Sahuarus` archivado.
- Sección 5.1: modelo SIR, R0, tamaño final con W de Lambert; figura 1 (vista 3D,
  sombreado, curvas de nivel).
- Sección 5.2: función de Weierstrass, redes escalera y mínimos cuadrados, tasa N^-alfa,
  Barron (con descripción de f gorro) y redes profundas; figura 2 y tabla 1 generadas por código.
- siunitx en `estilo/paquetes.tex` (agrupa desde 4 dígitos: 1 024) y en la sección 5.

## Pendiente

- [ ] Revisar la redacción de 5.1 y 5.2 (hay `\todo{[SDI/DP] ...}` en ambas).
- [ ] Que David González revise la cota C N^-alfa de la red escalera y la dimensión fractal.
- [x] Pie de la figura 1: mencionar las curvas de nivel y la línea del umbral (15-dic, vía MCP).
- [x] `\notaautores` en `main.tex` (15-dic, vía MCP): ordenar como el nuevo orden de autores
      (Peña, Díaz Infante, González).
- [x] `eq:DLObjective` indefinida (15-dic: ecuación movida a `ejemplo-juguete.tex`; si se vuelve a incluir `problema-aprendizaje.tex`, quitar una de las dos etiquetas): `problema-aprendizaje.tex` está comentado en `main.tex`.
- [x] Usar `\num{}` en las demás secciones (15-dic: 28 × 28 con \numproduct, 784 y 70 000 en 03-contexto; los años y los exponentes de \mathbb{R}^{28\times28} se dejan igual).
- [x] Leyendas pequeñas en el tercer panel de la figura 2 (15-dic: dos leyendas, la de estilo y la del acercamiento debajo del panel).
- [x] README de Overleaf (15-dic) (`src/tex/README.md`): actualizar el flujo (showyourwork,
      no subir nada a `figures/` ni `output/`).
- [ ] Antes de enviar: copia del .tex sin `\usepackage{showyourwork}` ni `\script{}`,
      tag `v1.0` + DOI de Zenodo y `CITATION.cff`.
- [ ] Ejemplos fBm y SIR con ruido: aún no están en el manuscrito.
