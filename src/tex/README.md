# El teorema de aproximación universal de Cybenko — SahuarUS

Manuscrito para el número especial de la revista **SahuarUS** (Universidad de Sonora).
Cierre: **15 de enero de 2027**. Extensión objetivo: unas 20 páginas.

El texto se edita **solo en Overleaf**. El código de los ejemplos vive en GitHub
(<https://github.com/SaulDiazInfante/cybenko-ejemplos>) y se conecta con este proyecto
mediante [showyourwork](https://show-your.work): ver *Flujo Overleaf ↔ GitHub* abajo.
Documento principal: `main.tex` (en Overleaf: *Menu → Main document → main.tex*).

## Estructura

```
main.tex                      # Arma el documento; no escribir contenido aquí
estilo/
  paquetes.tex                # Paquetes
  sahuarus.tex                # Formato oficial de la revista (NO MODIFICAR)
  teoremas.tex                # teorema, lema, definicion, observacion, ...
  macros.tex                  # Notación común (contrato de notación)
  logos/                      # Logos de la plantilla
secciones/
  00-resumen.tex              # Saúl (al final)
  01-introduccion.tex         # Saúl
  02-revision-literatura.tex  # Saúl y David Peña
  03-contexto/                # David Peña: redes, construcción, entrenamiento, ejemplo de juguete
  04-cybenko/                 # David González: preliminares y demostración
  05-ejemplo-simulacion.tex   # Saúl y David Peña
  06-conclusiones.tex         # Todos
  apendices/                  # Opcional
figuras/                      # Figuras hechas a mano (PDF), nombre-en-minusculas.pdf
figures/                      # GENERADAS por el código (showyourwork): NO subir ni editar
output/                       # Tablas y fragmentos .tex GENERADOS: NO subir ni editar
bibliografia/
  referencias.bib
  Sahuarus_IEEEtranS.bst      # Estilo de la revista (IEEE numérico)
borradores/                   # Textos que no entran a la compilación
```

## Convenciones

- **Cada quien edita solo sus archivos.** Para cambios en archivos ajenos: comentario de Overleaf o `\todo{[INICIALES] ...}`.
- **Nombres de archivo:** minúsculas, sin acentos ni espacios, palabras separadas con guion.
- **Etiquetas:** `sec:`, `eq:`, `thm:`, `lem:`, `def:`, `fig:`, `tab:` + nombre descriptivo (`\label{lem:sigmoidal-discriminatoria}`).
- **Referencias cruzadas:** `\cref{...}` (escribe «teorema 3», «ecuación (2)», etc.).
- **Citas:** `\cite{ApellidoAño}`; estilo numérico, no usar `\citet`/`\citep`.
- **Ambientes:** `teorema`, `lema`, `proposicion`, `corolario`, `definicion`, `observacion`, `ejemplo`, `proof`.
- **Comillas:** `<<texto>>` (no usar `"texto"`: babel en español lo interpreta como atajo).
- **Notación:** usar las macros de `estilo/macros.tex`; proponer nuevas allí.
- **Números y unidades:** `\num{1024}`, `\num{0.25}`, `\qty{3.5}{\percent}` (siunitx agrupa desde 4 dígitos: 1 024).
- **Versión final:** en `estilo/paquetes.tex` cambiar a `\usepackage[disable]{todonotes}`.

## Flujo Overleaf ↔ GitHub (showyourwork)

- **Overleaf → GitHub:** GitHub Actions copia el texto de Overleaf al repositorio en cada
  compilación de GitHub y una vez al día (07:00). No hay que hacer nada.
- **GitHub → Overleaf:** los scripts de `src/scripts/` generan las figuras y tablas y el
  mismo flujo las sube a `figures/` y `output/`. Si una figura cambia, se corrige el
  script en GitHub, nunca el PDF en Overleaf.
- **No borrar** `\usepackage{showyourwork}` ni las líneas `\script{...}` dentro de las
  figuras: dicen qué script genera cada figura. Se quitan solo en la copia para la revista.
- **PDF compilado por GitHub:** rama `main-pdf` del repositorio.
- Para pedir una figura o un ejemplo nuevo: `\todo{[INICIALES] ...}` o comentario a Saúl.
