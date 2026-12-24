# CLAUDE.md — manuscrito Cybenko (SahuarUS)

Contexto para retomar el proyecto (personas o Claude Code) después de `git clone`.
Estado y lista de tareas: `PENDIENTES.md`. Instalación y flujo: `README.md`.

## Qué es

Artículo en español *El teorema de aproximación universal de Cybenko* para el número
especial de la revista SahuarUS (Universidad de Sonora). Cierre de la revista: **15-ene-2027**.
Autores: David Peña, Saúl Díaz Infante y David González. Reglas de la revista: `src/tex/sahuarus.md`.

- Overleaf: proyecto "Numero especial para Sahuarus", id `6b023e135875e9e66444310c`
  (https://www.overleaf.com/project/6b023e135875e9e66444310c).
- GitHub (público desde el 18-dic-2026): https://github.com/SaulDiazInfante/cybenko-ejemplos.
  Se cita en el artículo como `\cite{DiazInfante2026codigo}`.

## Reparto: texto en Overleaf, código aquí

- **Texto (`.tex`, `.bib`) solo en Overleaf** (editor o MCP de Overleaf). Nunca editar
  localmente lo que lista `overleaf.pull` en `showyourwork.yml` (todo `src/tex/` salvo
  `figures/` y `output/`): showyourwork se niega a sobrescribirlo y la sincronización se detiene.
- **Código, datos y figuras aquí** (`src/scripts/`, `Snakefile`, `environment.yml`).
- Borradores de texto aún no aprobados: `notas/` (fuera de `src/tex/`, no se sincroniza).
- Al empezar: `git pull` y `gh run list --limit 3`.
- Después de editar en Overleaf: `gh workflow run build.yml --ref main`, esperar
  (`gh run watch <id> --exit-status`) y `git pull`. El CI hace commits
  "[showyourwork] overleaf sync [skip ci]".
- **Nunca** poner la marca de saltar CI en commits propios: ese commit no se compila.
- Lo que hay en `_to_delete/` no se borra: es la papelera local (ignorada por git).

### MCP de Overleaf (Claude Code)

`claude mcp add --transport http overleaf https://mcp.overleaf.com/mcp` y autenticarse.
Solo abre proyectos de los que Saúl es dueño. Flujo: `overleaf_fetch_file` →
`overleaf_edit_file` → `overleaf_compile_project` y revisar el log. Si `oldText` no
aparece, alguien más editó: volver a leer el archivo.

## Estructura del manuscrito (sección 4, ejemplos numéricos)

`src/tex/secciones/05-ejemplo-simulacion.tex`, en este orden:

| Subsección | Etiqueta | Script | Figura / tabla |
|---|---|---|---|
| 4.1 Función de Ricker (descenso de gradiente, paisaje de pérdida) | `sec:ejemplo-sombrero` | `visualizar_optimizacion_sombrero.py` | `fig:optimizacion-sombrero`, macros `\Sombrero*` |
| 4.2 Función de Weierstrass (tasa $N^{-\alpha}$) | `sec:ejemplo-weierstrass` | `ejemplo_weierstrass.py` | `fig:weierstrass`, `tab:weierstrass-tasas`, macros `\NeuronasAjuste*` |
| 4.3 Tamaño final SIR | `sec:ejemplo-sir` | `ejemplo_sir.py` | `fig:sir-superficies` |

La introducción (`01-introduccion.tex`) y el resumen (`00-resumen.tex`) enumeran los
ejemplos en ese mismo orden: si se reordena la sección, actualizar ambos.
En el texto se dice **función de Ricker**, no "sombrero mexicano" (decisión del 20-dic-2026);
"ondícula de Ricker" solo para el perfil $\psi$ de una variable. Los nombres internos
(archivos, etiquetas y macros `Sombrero*`) se conservan.
`ejemplo_fbm.py` y `ejemplo_sir_ruido.py` existen pero no están en el manuscrito.
`generar_visualizaciones_sombrero_franke.py` es exploratorio (no está en el `Snakefile`).

## Trampas conocidas (todas ocurrieron)

1. **Preprocesamiento de showyourwork**: compila con macros reducidas. Lo que compila en
   Overleaf puede fallar en el CI ("Undefined control sequence" en `syw__preprocess_xml`).
   - No usar `\eqref`/`\cref` dentro de `\caption`.
   - Cada `\variable{output/...tex}` necesita respaldos `\providecommand{\Macro}{?}`,
     **cada uno en una sola línea** (partir `\providecommand{` en varias líneas rompe el CI).
2. **Carrera con Overleaf**: si alguien edita mientras corre el CI, el push final a Overleaf
   se rechaza ("rejected ... fetch first"). No es un error del build: volver a correrlo.
3. **Figuras flotantes**: las figuras de más de media página con `[tbp]` quedan solas en una
   página. Usar `[!tb]` y, si flotan después de las Conclusiones, mover el entorno antes en
   el fuente (al inicio de su subsección).
4. **Superficies 3D en PDF**: `plot_surface` con aristas se ve casi negra en el PDF (cada
   arista mide ≥1 px). Usar `linewidth=0, edgecolor="none", antialiased=False,
   rasterized=True` y `savefig(..., dpi=300)`. Revisar siempre el PDF, no el PNG.
5. **Reproducibilidad del entrenamiento**: con tasa fija, Adam dio picos de pérdida que
   dependían del número de hilos; se usa `CosineAnnealingLR` y la figura del CI coincide
   con la local (pérdida final 1.8e-4, varianza PCA 98.1 %).
6. Los números que cita el texto salen de macros que escriben los scripts en
   `src/tex/output/`; no escribirlos a mano en el `.tex`. Excepción: las 800 épocas y las 512
   neuronas van a mano en el resumen, la introducción, la sección 4 y las conclusiones.
7. **Caracteres en el CI**: tectonic usa XeTeX con fuentes T1. "¿" y "¡" salían como "£" y "ą"; lo
   arregla `newunicodechar` en `estilo/paquetes.tex` (no quitarlo). « » “ ” – — escritos
   directamente también fallan: usar los comandos de LaTeX.

## Estilo

- Figuras: ancho de texto exacto (SahuarUS: 165.9 mm) o 190 mm, alto = ancho/φ,
  `savefig.bbox="standard"`, leyendas en filas debajo de los paneles; PDF + PNG a 300 dpi.
- Redacción: guía de A. Wallwork, *English for Writing Research Papers* (3.ª ed., 2023);
  resumen estructurado (contexto, objetivo, método, resultados, conclusiones), máximo 250
  palabras, sin abreviaturas ni referencias.
- Enfoque acordado (23-dic-2026): demostración autocontenida a partir de resultados clásicos
  adaptados, en dos lemas; los ejemplos sugieren cómo la irregularidad de la función afecta el ajuste
  por optimización. No plantearlo como lo que el teorema "deja sin responder". Oraciones cortas.
- Citar `Folland1999` (cap. 5 Hahn–Banach, cap. 7 Riesz) cuando se mencionen esos teoremas;
  confirmar números de teorema con el libro antes de enviar.
- Notación: pérdida $\Lambda(\boldsymbol\theta)$; red `eq:red-cybenko`; `\num{}`/`\qty{}` de siunitx.
