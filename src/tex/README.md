# El teorema de aproximación universal de Cybenko — SahuarUS

Manuscrito para el número especial de la revista **SahuarUS** (Universidad de Sonora).
Cierre: **15 de enero de 2027**. Extensión objetivo: unas 20 páginas.

Se edita **solo en Overleaf**; Saúl sincroniza con GitHub.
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
figuras/                      # Figuras en PDF, nombre-en-minusculas.pdf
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
- **Versión final:** en `estilo/paquetes.tex` cambiar a `\usepackage[disable]{todonotes}`.

## Código

Los ejemplos numéricos (Python) viven en un repositorio aparte; las figuras se exportan en PDF a `figuras/`.
