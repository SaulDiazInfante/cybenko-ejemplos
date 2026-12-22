# Vista previa local de la figura del ciclo de entrenamiento.
#   make          compila la figura (TikZ) y la página de prueba
#   make figura   solo la figura: build/ciclo_entrenamiento.pdf
#   make limpiar  borra build/ y los auxiliares
# Los formatos finales (PDF, SVG, EPS, PNG) los genera src/scripts/ciclo_entrenamiento.py.
FUENTE := ../../src/scripts/ciclo_entrenamiento.tex
FIGURA := build/ciclo_entrenamiento.pdf

.PHONY: todo figura limpiar
todo: prueba-figura.pdf

figura: $(FIGURA)

$(FIGURA): $(FUENTE)
	@mkdir -p build
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build $(FUENTE) >/dev/null

prueba-figura.pdf: prueba-figura.tex $(FIGURA)
	latexmk -pdf -interaction=nonstopmode -halt-on-error -quiet prueba-figura.tex

limpiar:
	latexmk -C -quiet prueba-figura.tex
	rm -rf build
