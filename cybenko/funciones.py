"""Funciones objetivo continuas en el cuadrado unitario I_2 = [0,1]^2."""
import numpy as np
from scipy.special import lambertw


def malla(n):
    """Malla regular n x n en [0,1]^2. Devuelve (X1, X2, X) con X de forma (n*n, 2)."""
    g = np.linspace(0.0, 1.0, n)
    X1, X2 = np.meshgrid(g, g, indexing="ij")
    return X1, X2, np.c_[X1.ravel(), X2.ravel()]


def superficie_fbm(n, hurst, semilla):
    """Superficie browniana fraccionaria en una malla n x n, normalizada a [0,1].

    Síntesis espectral: espectro de potencia ~ |k|^-(2H+2). Con la semilla fija
    (omega fijo) es una sola función continua y no diferenciable; H en (0,1)
    controla la rugosidad (H menor = más rugosa).
    """
    rng = np.random.default_rng(semilla)
    kx = np.fft.fftfreq(n)[:, None]
    ky = np.fft.fftfreq(n)[None, :]
    k = np.sqrt(kx**2 + ky**2)
    k[0, 0] = 1.0
    amp = k ** (-(hurst + 1.0))
    amp[0, 0] = 0.0
    z = np.real(np.fft.ifft2(amp * np.exp(2j * np.pi * rng.random((n, n)))))
    return (z - z.min()) / (z.max() - z.min())


# --- Tamaño final de una epidemia SIR con vacunación ---------------------------
R0_MIN, R0_MAX = 0.5, 5.0


def tamano_final_sir(R0, p):
    """Fracción final de infectados z(R0, p) del modelo SIR con cobertura de vacunación p.

    Resuelve z = (1 - p)(1 - exp(-R0 z)) (relación de Kermack-McKendrick):
        z = (1 - p) + W0(-a e^{-a}) / R0,  a = R0 (1 - p),  si a > 1;  z = 0 si a <= 1.
    Es continua pero no diferenciable sobre el umbral de inmunidad de rebaño R0 (1 - p) = 1.
    """
    R0 = np.asarray(R0, dtype=float)
    p = np.asarray(p, dtype=float)
    a = R0 * (1.0 - p)
    rama = np.real(lambertw(-a * np.exp(-a)))
    return np.where(a > 1.0, (1.0 - p) + rama / R0, 0.0)


def sir_en_cubo(X):
    """z como función de x in [0,1]^2, con R0 = R0_MIN + (R0_MAX - R0_MIN) x1 y p = x2."""
    R0 = R0_MIN + (R0_MAX - R0_MIN) * X[:, 0]
    return tamano_final_sir(R0, X[:, 1])
