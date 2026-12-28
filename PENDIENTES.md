# Pendientes — manuscrito Cybenko (SahuarUS)

Estado al 28-dic-2026 (cierre de la revista: 15-ene-2027). PDF actual: 21 páginas
(rama `main-pdf`).

## Cómo retomar

```bash
git clone https://github.com/SaulDiazInfante/cybenko-ejemplos.git   # o git pull si ya existe
cd cybenko-ejemplos
gh run list --limit 3         # ver el último build
```

- Reglas del proyecto y trampas conocidas: `CLAUDE.md`. Instalación: `README.md`.
- El texto se edita **solo en Overleaf** (id `6b023e135875e9e66444310c`); el código, aquí.
  No editar `src/tex/` localmente.
- Para forzar una sincronización: `gh workflow run build.yml --ref main`, esperar y `git pull`.
- No escribir la marca de "saltar CI" en los mensajes de commit: GitHub no compila ese commit.

## Para retomar (siguiente paso)

1. **Ejemplo de juguete, 2.3 (DP):** su texto se borró en Overleaf (sincronizado el 25-dic) y solo queda
   la primera oración. Preguntar a David Peña si lo está reescribiendo. El texto anterior está en git
   (`git show 97a1f2c:src/tex/secciones/03-contexto/ejemplo-juguete.tex`) y una versión corregida, en
   `notas/correcciones-2.3-2.4.md` (no aplicada). `notas/borrador-2.2.tex` quedó en parte superado por la
   2.2 actual: revisarlo contra Overleaf.
2. **Motivación, 2.1 (DP):** ya tiene texto (MNIST). Corregir acentos y cotejar dos datos con una fuente:
   quién construyó MNIST (no parece haber sido la Oficina del Censo) y si sus imágenes son en escala de
   grises, no 0 y 1.
3. **Declaración de IA:** SDI confirmó el párrafo "Creación" el 28-dic y se quitó su `\todo`. Falta que DP y
   DG digan si usaron otra herramienta de IA, si DG la usó en la demostración y DP en la sección 2.
4. **DG:** revisar el párrafo nuevo de los preliminares.
5. **SDI:** cotejar con el libro los números de Folland que faltan.
6. **Los tres:** revisar las Conclusiones. Luego, seguir con la lista "Pendiente" de abajo.

## Estructura actual del artículo

Resumen estructurado (247 palabras; máximo 250) · 1 Introducción (págs. 2–4, con la línea de tiempo) ·
2 Contexto (redes, notación, ejemplo de juguete) · 3 Teorema de Cybenko (preliminares y
demostración) · 4 Ejemplos numéricos: 4.1 función de Ricker, 4.2 Weierstrass, 4.3 SIR
(págs. 9–13) · 5 Conclusiones y discusión (borrador) · Declaración sobre el uso de IA (borrador) ·
Agradecimientos (proyecto CBF2023-2024-1358) · Apéndice.

## Hecho el 28-dic (texto, en Overleaf)

- **Agradecimientos** escritos: proyecto CBF2023-2024-1358 de SDI. La frase "Proyecto apoyado por el
  Conahcyt en el año 2024" la exige el convenio C-373/2024 (cláusula décima primera): no quitarla.
- Declaración de IA: quitado el `\todo` de "Creación".
- Erratas corregidas en la introducción y las conclusiones, tras ediciones hechas en Overleaf. En esas
  ediciones se quitó de las Conclusiones la oración que citaba el código; la cita sigue en la introducción.

## Hecho el 23-dic (texto, en Overleaf)

- **Resumen** revisado parte por parte con SDI; se quitó su `\todo`. Las 800 épocas y las 512
  neuronas están escritas a mano: actualizarlas si cambian los scripts.
- **Introducción**: párrafos 1 y 2, objetivos y resultados principales reescritos. Los encabezados
  "Nuestro propósito" y "Resultados principales" están comentados. Enfoque acordado: demostración
  autocontenida a partir de resultados clásicos adaptados, en dos lemas; los ejemplos sugieren cómo
  la irregularidad afecta el ajuste por optimización (no hablar de lo que el teorema "deja sin responder").
- Dato de citas en la introducción: Crossref, 11 685 el 23-dic-2026 (el texto dice "más de 11 000").
- **Preliminares** (sección 3): párrafo nuevo que aclara que (A3), (A4) y (A7) se enuncian sin demostrar.
- **"¿" salía como "£" en el PDF del CI**: tectonic usa XeTeX y, con fuentes T1, el código de "¿" es "£".
  Arreglo con `newunicodechar` en `estilo/paquetes.tex` ("¿" y "¡"). Con ese motor también fallan
  « » “ ” – — escritos directamente: usar `<<`, `>>`, ``` `` ```, `''`, `--` y `---`.
- **Sección 4 (inicio), Conclusiones y "Estado del arte"** alineados con ese enfoque. Las Conclusiones
  siguen pendientes de revisión por los tres.
- **Declaración de diligencia sobre el uso de IA**, sin número, entre Conclusiones y Agradecimientos
  (marco 4D de Dakan y Feller, `Dakan2025`). Es un borrador con `\todo`.
- **Referencias cotejadas**: Hardy (1916), Weierstrass (1872/1895), Lu et al. (2017), Shen, Yang y Zhang
  (2022), libro de la AMS (2025, vol. 252), van Neerven 5.30, Folland caps. 5 y 7 (5.8, 7.8, 7.15, 7.17).
  La división en dos partes es de Cybenko (su teorema 1 y su lema 1). Los autores deben confirmarlo.
- **Barron corregido** (introducción y 4.2): acota el error cuadrático por $(2rC_f)^2/N$; el orden
  $C_f/\sqrt N$ es el de la norma $L^2$.
- Sección 4.1: quitado el `\eqref{eq:loss_function-regression}` que salía "??".

## Hecho el 22-dic

- **Figura 2 (ciclo de entrenamiento) rehecha en TikZ**: fuente `src/scripts/ciclo_entrenamiento.tex`,
  exportada por `src/scripts/ciclo_entrenamiento.py` (regla `ciclo_entrenamiento`) a
  `src/tex/figures/ciclo-entrenamiento.{pdf,svg,eps,png}` (tectonic + Ghostscript + PyMuPDF;
  165.9 × 102.5 mm). Vista previa local: `make` en `notas/figura-loop/`.
  - Red como grafo dirigido: un nodo $x_m=(x_{m,1},\dots,x_{m,n})^{\top}$, $m=1,\dots,M$;
    neuronas $\sigma(w_j^{\top}x_m+\theta_j)$; salida $\sum_j\alpha_j\sigma(w_j^{\top}x_m+\theta_j)$.
  - Ciclo con la notación de Spiliopoulos et al. (2025): $\mathcal D=\{(x_m,y_m)\}_{m=1}^M$,
    $\Lambda(\boldsymbol\theta)$, $\boldsymbol\theta_{k+1}=\boldsymbol\theta_k-\eta_k\nabla\Lambda$, épocas $k=0,\dots,K-1$.
  - En Overleaf: `\includegraphics{ciclo-entrenamiento.pdf}`, pie "Adaptada de Chollet2021, con la
    notación de Spiliopoulos2025" y párrafo de 2.2 con $\mathcal D$, $y_m$ y épocas.
- **Pesos con $w$ en todo el artículo** (antes $y$): introducción (`eq:red-cybenko`), enunciado
  del teorema y demostración (17 cambios); $x\in I_n=[0,1]^n$, $w_j\in\mathbb R^n$, $\alpha_j,\theta_j\in\mathbb R$.
- Arreglos del CI: `\includegraphics` sin extensión (MissingInputException) y un "ret" suelto
  antes de `\documentclass` en `main.tex`.

## Hecho el 20-dic

- "Sombrero mexicano" pasa a **función de Ricker** en el texto, la figura 2 y el README, con
  la cita `Ricker1953`. Los nombres internos (`Sombrero*`) se conservan.
- Borrador de Conclusiones y discusión en Overleaf, sin la tabla de "quién demostró qué".
- Figura 4 (SIR): superficies sin aristas y rasterizadas; ya no salen grises en el PDF.
- Bibliografía sin los 19 `url` que repetían el DOI.
- DOI como enlaces a `https://doi.org/…` (cambio en `Sahuarus_IEEEtranS.bst`); ahora también
  salen en libros, capítulos y `misc` (arXiv).
- Sección 3 revisada en Overleaf: el Lema 4 ya pide $\sigma$ acotada.

## Hecho el 17 y 18-dic

- Sección 4.1 nueva: función de Ricker (entonces "sombrero mexicano") entrenada con Adam (tasa coseno, reproducible) y
  paisaje de pérdida en el plano PCA (`visualizar_optimizacion_sombrero.py`, regla
  `optimizacion_sombrero`). Superficies rasterizadas para que no salgan negras en el PDF.
- Introducción condensada a ~3 páginas (de 1 870 a ~1 200 palabras) y resumen estructurado
  según Wallwork (sec. 12.5).
- Sección 4 condensada de ~7 a ~4 páginas; párrafo introductorio con el plan de la sección;
  orden final sombrero → Weierstrass → SIR (también en la introducción y el resumen).
- Repositorio público y citado como `\cite{DiazInfante2026codigo}` (referencia [10]).
- `CLAUDE.md` con las reglas y trampas del proyecto para retomar desde un clon.

## Pendiente

- [ ] **Revisar entre los tres el borrador de Conclusiones** (sección 5).
- [ ] **Corregir la Motivación (2.1) y recuperar o reescribir 2.3** (DP): ver "Para retomar", puntos 1 y 2.
- [ ] Que David González revise el párrafo nuevo de los preliminares.
- [ ] **Declaración de diligencia sobre el uso de IA** (`secciones/07-diligencia-ia.tex`): resolver sus
      tres `\todo`. DP y DG: confirmar el párrafo "Creación" (autoría de las ideas, confidencialidad, otras
      herramientas de IA). Los tres: confirmar la revisión final. DG: uso de IA en la demostración. DP: uso de IA en la sección 2.
- [ ] Preguntar a SahuarUS si tiene política o formato para declarar el uso de IA.
- [ ] Quitar de Overleaf `figuras/loop-entrenamiento.pdf` (ya no se usa).
- [ ] Locales sin seguimiento: `src/scripts/loop_entrenamiento.{tex,pdf}` (versión vieja de la
      figura 2) y `src/tex/main.pdf`; moverlos a `_to_delete/` si nadie los usa.
- [ ] `notas/figura-loop/prueba-figura.tex`: su párrafo no tiene la redacción final de 2.2.
- [ ] **Versión anónima para el envío** (la pide `src/tex/sahuarus.md`): sin autores, correos ni
      ORCID, sin apellidos en el encabezado, sin Agradecimientos y sin la cita ni los enlaces al repositorio.
- [ ] Confirmar con SahuarUS que acepta el `.bst` modificado (DOI con enlace y en libros/misc);
      si no, revertir las 4 líneas de `format.doi`.
- [ ] Encabezado de portada en la página donde empieza la bibliografía (pág. 14): quitarlo.
- [ ] Lema 4: $s$ es a la vez la función $s(x)$ y la constante $\sup|\sigma|$; cambiar una.
- [ ] Ricker (1953): falta ver el original. Wang (2015, doi 10.1093/gji/ggu384) le atribuye
      $(1-\omega_p^2\tau^2/2)e^{-\omega_p^2\tau^2/4}$, que con $t=\omega_p\tau/\sqrt2$ es nuestra $\psi(t)$.
- [ ] `\todo` abiertos en el texto: [DG] preliminares
      y demostración (sección 3); [DG/DP] decidir si se usa el apéndice. Los de la sección 4 se quitaron al reformatearla el 18-dic, pero su
      redacción (sobre todo 4.1, Ricker) sigue pendiente de revisión por SDI/DP.
- [ ] Que David González revise la cota C N^-alfa de la red escalera y la dimensión fractal.
- [ ] Que David Peña revise la condensación de su sección 2 en la introducción.
- [ ] Decidir el autor de la referencia del código (hoy solo S. Díaz Infante; ¿los tres?).
- [ ] Cotejar con el libro o el artículo: Folland 1.16, 2.24, 3.4, 10.1 y pág. 88; Mhaskar (1996),
      fórmula $\varepsilon^{-n/r}$ (solo se leyó el resumen). Lo demás se cotejó el 23-dic (ver arriba).
- [ ] Revisar la extensión: el PDF pasó de 18 a 20 páginas con la sección 2 de DP y a 21 con la
      declaración de uso de IA.
- [ ] Antes de enviar: copia del .tex sin `\usepackage{showyourwork}` ni `\script{}`,
      tag `v1.0` + DOI de Zenodo, `CITATION.cff` y licencia del código (el repo no tiene).
- [ ] Antes de enviar: si la revista pide figuras sueltas, generar una versión PNG de la
      figura 1 con los números [n] ya fijos (hoy solo aparecen en el PDF compilado).
- [ ] Ejemplos fBm y SIR con ruido: siguen fuera del manuscrito (decidir si entran).

## Historial (14–16-dic)

- Migración a showyourwork (Overleaf ↔ GitHub); repo `Numero-especial-para-Sahuarus` archivado.
- Ejemplos SIR y Weierstrass con figuras y tabla generadas por código; siunitx en todo el texto.
- Teorema de Hardy, exponente de Hölder, revisión de la literatura (18 referencias nuevas),
  citas a Folland1999, línea de tiempo (`linea_tiempo.py`) con marcadores [n] como capa LaTeX.
