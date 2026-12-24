# Correcciones propuestas: secciones 2.3 y 2.4 (para David Peña)

Preparado el 23-dic-2026 sobre la versión de Overleaf de `secciones/03-contexto/ejemplo-juguete.tex`.
Nada de esto se ha aplicado. En el PDF, 2.3 es "Un ejemplo de juguete" y 2.4 "Conjunto de Datos";
las dos están en ese archivo.

## A. Errores (conviene corregirlos en cualquier caso)

| # | Dice | Propuesta | Motivo |
|---|---|---|---|
| 1 | Dos `\caption` en la misma tabla | Dejar uno | LaTeX la numera dos veces: el lector ve "Tabla 1" y "Tabla 2" en una sola tabla, y las siguientes se recorren |
| 2 | "cruzamos en \ref{tab:…}" | "en la Tabla~\ref{tab:…}" | Se lee "cruzamos en 1" |
| 3 | "Figura $\ref{…}$" | "Figura~\ref{…}" | La referencia está en modo matemático y puede separarse de "Figura" al final de una línea |
| 4 | "nuestro interés esta" | "está" | Acento |
| 5 | "el renglon, columna que la suma nos de" | "el renglón y la columna cuya suma es" | Acentos y redacción |
| 6 | "la función que genero la tabla" | "que generó" | Acento; además, la oración "Pero usando…" no tiene verbo principal |
| 7 | "los datos que usaremos … será una partición" | "serán" | Concordancia |
| 8 | "una tabla donde fueron previamente calculados" | "una tabla de valores calculados previamente" | "calculados" no concuerda con "probabilidades" |

## B. Notación (para que coincida con el resto del artículo)

| # | Dice | Propuesta | Motivo |
|---|---|---|---|
| 9 | Red $\mathfrak m(x;\Theta)$ | $G(x)$, con parámetros $\boldsymbol\theta$ | Es la notación de la ecuación (1) y de la sección 2.2 |
| 10 | $F(x)$ en el texto, $\Phi(z)$ en la tabla | $\Phi(z)$ en ambos | Es la misma función |
| 11 | $\mathcal P(Z\le x)$ y $P(Z\le z)$; $Z$ sin definir | $P(Z\le z)$, "donde $Z$ es una variable normal estándar" | Una sola notación |
| 12 | Intervalo $[-4,4]$ | Reescalar: $f(x)=\Phi(8x-4)$, $x\in I_1=[0,1]$ | El teorema se enuncia en $I_n=[0,1]^n$. La sección 4.3 reescala igual |
| 13 | "partición de 10 puntos" | $x_m=(m-1)/9$, $m=1,\dots,M$, con $M=10$, y $y_m=f(x_m)$ | Usa el conjunto $\mathcal D$ de la sección 2.2 y precisa los puntos |

## C. Formato

| # | Dice | Propuesta | Motivo |
|---|---|---|---|
| 14 | `$$ … $$` | `\[ … \]` o `equation` | `$$` altera los espacios en LaTeX |
| 15 | "Figura 2" dentro de una fórmula | Explicarlo en el texto | Es una frase, no una fórmula |
| 16 | `c\|ccccc` con `\toprule` | `cccccc` | `booktabs` deja huecos en las líneas verticales |

## D. Decisiones de David

1. **¿El ejemplo termina?** Anuncia "construir una red neuronal", pero acaba en los datos: no dice cuántas
   neuronas tiene, ni cómo se entrena, ni qué error alcanza. Opciones: (a) añadir un párrafo y una figura
   pequeña con el resultado, para lo que haría falta un script nuevo; (b) decir que ilustra solo los datos y
   remitir a la sección 4.1 para el entrenamiento. El texto de abajo usa (b).
2. **¿2.4 debe ser una subsección?** "Conjunto de Datos" es parte del ejemplo. El texto de abajo quita ese
   encabezado; si se conserva, sería `\subsubsection{Conjunto de datos}`.
3. **Por qué basta $[-4,4]$:** se añade que fuera de ese intervalo queda una probabilidad menor que $10^{-4}$.

## E. Texto completo con todo lo anterior

```latex
Para ilustrar estas ideas, construyamos los datos con los que una red neuronal
$G$ aprendería a aproximar la función de distribución normal estándar,
\[
    \Phi(z) = P(Z\leq z)
    = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{z} e^{-t^2/2}\,dt,
\]
donde $Z$ es una variable aleatoria normal estándar. Basta aproximarla en el
intervalo $[-4,4]$, porque la probabilidad de que $Z$ quede fuera de él es menor
que $10^{-4}$. Para trabajar en $I_1=[0,1]$, como en el teorema de Cybenko,
reescalamos la variable con $z=8x-4$ y tomamos como función objetivo
\[
    f(x)=\Phi(8x-4),\qquad x\in I_1.
\]

Sin una computadora, estas probabilidades se consultan en una tabla de valores
calculados previamente, como la Tabla~\ref{tab:extract_normal_estandar}. Por
ejemplo, para calcular $P(Z\leq 0.52)$ buscamos el renglón y la columna cuya suma
es $0.52$, es decir, $0.5$ y $0.02$, y obtenemos $0.6985$.

\begin{table}[htbp]
    \centering
    \caption{Extracto de una tabla de la distribución normal estándar acumulada,
             $\Phi(z)=P(Z\leq z)$. El renglón da $z$ hasta el primer decimal y la
             columna, el segundo.}
    \label{tab:extract_normal_estandar}
    \begin{tabular}{cccccc}
        \toprule
        $z$ & $0.00$ & $0.01$ & $0.02$ & $0.03$ & $0.04$ \\
        \midrule
        0.0 & 0.5000 & 0.5040 & 0.5080 & 0.5120 & 0.5160 \\
        0.1 & 0.5398 & 0.5438 & 0.5478 & 0.5517 & 0.5557 \\
        0.2 & 0.5793 & 0.5832 & 0.5871 & 0.5910 & 0.5948 \\
        0.3 & 0.6179 & 0.6217 & 0.6255 & 0.6293 & 0.6331 \\
        0.4 & 0.6554 & 0.6591 & 0.6628 & 0.6664 & 0.6700 \\
        0.5 & 0.6915 & 0.6950 & 0.6985 & 0.7019 & 0.7054 \\
        \bottomrule
    \end{tabular}
\end{table}

La red de la Figura~\ref{fig:loop-entrenamiento} aprende de pares como los de la
tabla: recibe una entrada y su predicción se compara con el valor esperado. En
lugar de leer los valores de la tabla, los calculamos con la función que la
generó. El conjunto de entrenamiento es
$\mathcal D=\{(x_m,y_m)\}_{m=1}^{M}$, con $M=10$ puntos equidistantes de $I_1$,
\[
    x_m=\frac{m-1}{9},\qquad y_m=f(x_m),\qquad m=1,\dots,10.
\]
Entrenar la red consiste en elegir sus parámetros $\boldsymbol\theta$ para que
$G(x_m)$ se acerque a $y_m$. En la~\cref{sec:ejemplo-sombrero} seguimos ese
proceso con otra función.
```
