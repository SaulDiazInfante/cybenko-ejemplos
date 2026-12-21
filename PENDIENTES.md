# Pendientes — manuscrito Cybenko (SahuarUS)

Estado al 20-dic-2026 (cierre de la revista: 15-ene-2027). PDF actual: 18 páginas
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

1. **Sección 2.2:** el borrador corregido está en `notas/borrador-2.2.tex`, con las decisiones
   abiertas en el encabezado (título, notación quitada, 2.1 vacía). Falta que SDI lo apruebe y
   ponerlo en Overleaf con un `\todo{[DP] revisar}` para David Peña; luego CI + `git pull`.
2. Seguir con la lista "Pendiente" de abajo.

## Estructura actual del artículo

Resumen estructurado (~247 palabras) · 1 Introducción (págs. 2–4, con la línea de tiempo) ·
2 Contexto (redes, notación, ejemplo de juguete) · 3 Teorema de Cybenko (preliminares y
demostración) · 4 Ejemplos numéricos: 4.1 función de Ricker, 4.2 Weierstrass, 4.3 SIR
(págs. 9–13) · 5 Conclusiones y discusión (borrador) · Agradecimientos (vacío) · Apéndice.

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
- [ ] **Escribir** la Motivación (2.1) y los Agradecimientos: están vacíos.
- [ ] **Corregir la sección 2.2** (DP): índices de las sumas, $\mathcal Y=\mathbb R$,
      $\mathfrak m$ y $\Theta$ sin definir, erratas y frase final. Borrador: `notas/borrador-2.2.tex`.
- [ ] **Versión anónima para el envío** (la pide `src/tex/sahuarus.md`): sin autores, correos ni
      ORCID, sin apellidos en el encabezado y sin la cita ni los enlaces al repositorio.
- [ ] Confirmar con SahuarUS que acepta el `.bst` modificado (DOI con enlace y en libros/misc);
      si no, revertir las 4 líneas de `format.doi`.
- [ ] Encabezado de portada en la página donde empieza la bibliografía (pág. 14): quitarlo.
- [ ] Lema 4: $s$ es a la vez la función $s(x)$ y la constante $\sup|\sigma|$; cambiar una.
- [ ] Confirmar en Ricker (1953) la forma $(1-t^2)e^{-t^2/2}$.
- [ ] `\todo` abiertos en el texto: [SDI] revisar el resumen estructurado; [DG] preliminares
      y demostración (sección 3); [DG/DP] decidir si se usa el apéndice; [SDI] agradecimientos
      y financiamiento. Los de la sección 4 se quitaron al reformatearla el 18-dic, pero su
      redacción (sobre todo 4.1, Ricker) sigue pendiente de revisión por SDI/DP.
- [ ] Que David González revise la cota C N^-alfa de la red escalera y la dimensión fractal.
- [ ] Que David Peña revise la condensación de su sección 2 en la introducción.
- [ ] Decidir el autor de la referencia del código (hoy solo S. Díaz Infante; ¿los tres?).
- [ ] Verificar contra las fuentes: enunciado del teorema de Hardy, entrada Weierstrass1872,
      capítulos de Folland (5 y 7), lo que se afirma de Lu et al. (ancho n+4, L^1) y
      Shen, Yang y Zhang (módulo de continuidad). Fecha del libro de la AMS (2025 o 2026).
- [ ] Bajar a 17 páginas si hace falta: hoy la bibliografía ocupa unos 2/3 de la pág. 18.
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
