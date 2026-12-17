# Pendientes — manuscrito Cybenko (SahuarUS)

Estado al 16-dic-2026 (cierre de la revista: 15-ene-2027).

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

## Hecho el 16-dic

- Sección 5.2: teorema de Hardy, definición del exponente de Hölder, condiciones de
  Weierstrass (1872) frente a Hardy, justificación de la convergencia uniforme de W' si ab<1,
  tabla de los valores de a (Tabla 1); notación unificada W_{a,b} / W_{a,3} (texto y figura).
- Introducción: párrafos "Authors' objectives", "Introduction to the literature" y
  "Review of the literature" (libros recientes y artículos más citados, búsqueda con
  Consensus, Undermind y web). La antigua sección 2 quedó condensada ahí y comentada en main.tex.
- Citas a Folland1999 para Hahn--Banach y Riesz; 18 referencias nuevas en referencias.bib.
- Figura 1 (línea de tiempo): `src/scripts/linea_tiempo.py`; los marcadores [n] son una capa
  LaTeX (`output/linea-tiempo-citas.tex`) para que sigan a la numeración de la bibliografía.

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
- [ ] Verificar contra las fuentes: enunciado del teorema de Hardy, entrada Weierstrass1872,
      capítulos de Folland (5 y 7), y lo que se afirma de Lu et al. (ancho n+4, L^1) y
      Shen, Yang y Zhang (módulo de continuidad). Fecha del libro de la AMS (2025 o 2026).
- [ ] Que David Peña revise la condensación de su sección 2 en la introducción.
- [ ] Párrafo "Review of the literature": decidir si se fusiona con "Accepted state of the art"
      (hay solapamiento) y redactar "Authors' contribution", "Aim", "Main results" y "Outline".
- [ ] Antes de enviar: si la revista pide figuras sueltas, generar una versión PNG de la
      figura 1 con los números [n] ya fijos (hoy solo aparecen en el PDF compilado).
