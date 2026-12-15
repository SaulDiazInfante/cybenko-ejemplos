"""Redes de una capa oculta con activación sigmoide (forma de Cybenko):

    G(x) = sum_{j=1}^N alpha_j * sigma(w_j^T x + theta_j).
"""
import numpy as np


def sigmoide(t):
    """Sigmoide logística, escrita con tanh para evitar desbordamientos."""
    return 0.5 * (1.0 + np.tanh(0.5 * t))


class RedCybenko:
    """Red G con pesos internos (w_j, theta_j) aleatorios y alpha por mínimos cuadrados.

    Cada w_j tiene dirección uniforme y norma ~ escala; theta_j se elige para que el
    hiperplano w_j^T x + theta_j = 0 pase por un punto aleatorio de [0,1]^d. Así las
    sigmoides son "escalones suaves" repartidos en el dominio, como en la prueba de Cybenko.
    """

    def __init__(self, N, escala=20.0, semilla=0):
        self.N, self.escala, self.semilla = N, escala, semilla

    def _rasgos(self, X):
        return sigmoide(X @ self.W.T + self.theta)

    def ajustar(self, X, y, lam=1e-6):
        rng = np.random.default_rng(self.semilla)
        d = X.shape[1]
        W = rng.normal(size=(self.N, d))
        W /= np.linalg.norm(W, axis=1, keepdims=True)
        self.W = W * self.escala * rng.uniform(0.5, 1.5, size=(self.N, 1))
        c = rng.random((self.N, d))
        self.theta = -np.sum(self.W * c, axis=1)
        A = self._rasgos(X)
        self.alpha = np.linalg.solve(A.T @ A + lam * np.eye(self.N), A.T @ y)
        return self

    def __call__(self, X):
        return self._rasgos(X) @ self.alpha


def mejor_red(Xtr, ytr, Xev, yev, N, escalas=(5, 10, 20, 40, 80), semilla=1):
    """Ajusta una RedCybenko por cada escala y devuelve la de menor error sup en (Xev, yev)."""
    mejor = None
    for s in escalas:
        red = RedCybenko(N, escala=s, semilla=semilla).ajustar(Xtr, ytr)
        e = np.max(np.abs(red(Xev) - yev))
        if mejor is None or e < mejor[1]:
            mejor = (red, e)
    return mejor


def entrenar_adam(Xtr, ytr, N, epocas=4000, lr=1e-2, semilla=0):
    """Entrena todos los parámetros de G por descenso de gradiente (Adam). Requiere torch.

    Sirve para contrastar: el teorema garantiza que G existe, no que el entrenamiento la encuentre.
    """
    import torch

    torch.manual_seed(semilla)
    X = torch.tensor(Xtr, dtype=torch.float32)
    y = torch.tensor(ytr, dtype=torch.float32)
    modelo = torch.nn.Sequential(torch.nn.Linear(X.shape[1], N), torch.nn.Sigmoid(),
                                 torch.nn.Linear(N, 1))
    opt = torch.optim.Adam(modelo.parameters(), lr=lr)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, epocas)
    for _ in range(epocas):
        opt.zero_grad()
        perdida = torch.mean((modelo(X).squeeze(-1) - y) ** 2)
        perdida.backward()
        opt.step()
        sched.step()

    def G(Xn):
        with torch.no_grad():
            return modelo(torch.tensor(Xn, dtype=torch.float32)).squeeze(-1).numpy()

    return G


class RedEscalera:
    """Red de una capa oculta construida a mano, sin entrenamiento (idea de la prueba en 1D).

    Con nodos x_0 < ... < x_N y valores f(x_j), cada neurona es un escalón suave
    que sube f(x_j) - f(x_{j-1}) en el punto medio entre x_{j-1} y x_j:

        G(x) = f(x_0) + sum_{j=1}^N [f(x_j) - f(x_{j-1})] sigma(k (x - m_j)).

    Si f tiene módulo de continuidad omega, el error sup es del orden de omega(1/N).
    """

    def __init__(self, nodos, valores, pendiente):
        self.m = 0.5 * (nodos[1:] + nodos[:-1])
        self.saltos = np.diff(valores)
        self.base = valores[0]
        self.k = pendiente
        self.N = len(self.saltos)

    def __call__(self, X):
        x = np.asarray(X).reshape(-1)
        return self.base + sigmoide(self.k * (x[:, None] - self.m[None, :])) @ self.saltos
