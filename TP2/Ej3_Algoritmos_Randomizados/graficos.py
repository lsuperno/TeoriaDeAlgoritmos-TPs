"""Genera los graficos del Ej 3 a partir de resultados/*.csv"""
import csv
import math
import statistics

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def leer_csv(ruta):
    with open(ruta) as arch:
        return list(csv.DictReader(arch))


def ajustar(columnas, y):
    """Minimos cuadrados sobre el error RELATIVO: minimiza suma(((ajuste - y) / y)^2).
    Se usa error relativo porque los tiempos van de microsegundos a segundos; con el error
    absoluto el ajuste quedaria dominado por el punto mas grande."""
    y = np.array(y)
    A = np.array(columnas).T / y[:, None]
    coef = np.linalg.lstsq(A, np.ones_like(y), rcond=None)[0]
    return coef


def ajustar_absoluto(columnas, y):
    """Minimos cuadrados clasicos (error absoluto), igual que en el TP1."""
    A = np.array(columnas).T
    return np.linalg.lstsq(A, np.array(y), rcond=None)[0]


def error_relativo_maximo(y, y_aj):
    return float(np.max(np.abs((np.array(y_aj) - np.array(y)) / np.array(y))))


def r2(y, y_aj):
    y = np.array(y)
    y_aj = np.array(y_aj)
    return 1 - np.sum((y - y_aj) ** 2) / np.sum((y - y.mean()) ** 2)


def grafico_tiempos():
    filas = leer_csv("resultados/tiempos.csv")
    n = np.array([int(f["n"]) for f in filas], dtype=float)
    t_g = np.array([float(f["t_greedy"]) for f in filas])
    t_r = np.array([float(f["t_random"]) for f in filas])
    con_pd = [f for f in filas if f["t_pd"] != ""]
    n_pd = np.array([int(f["n"]) for f in con_pd], dtype=float)
    t_pd = np.array([float(f["t_pd"]) for f in con_pd])
    K_ITER = int(filas[0]["iteraciones"])
    informe = []

    # Greedy: T = c1 * n * log2(n)
    c1 = ajustar_absoluto([n * np.log2(n)], t_g)[0]
    teo_g = lambda x: c1 * x * np.log2(x)
    informe.append("greedy: T = %.3e * n*log2(n)   R2=%.5f  error relativo max=%.1f%%" % (c1, r2(t_g, teo_g(n)), 100 * error_relativo_maximo(t_g, teo_g(n))))
    # Randomizado: T = c1*n*log2(n) + K*(a + c2*n). c1 es el del Greedy (mismo ordenamiento);
    # a = costo fijo por iteracion (sorteos, llamadas), c2 = costo de una pasada por elemento.
    a, c2 = ajustar([K_ITER * np.ones_like(n), K_ITER * n], t_r - teo_g(n))
    teo_r = lambda x: c1 * x * np.log2(x) + K_ITER * (a + c2 * x)
    desvios = 100 * (teo_r(n) - t_r) / t_r
    informe.append("random: T = %.3e*n*log2(n) + K*(%.3e + %.3e*n) (K=%i)   R2=%.5f" % (c1, a, c2, K_ITER, r2(t_r, teo_r(n))))
    informe.append("random: desvio (teorico-medido)/medido por n: " + ", ".join("%i:%+.0f%%" % (int(x), d) for x, d in zip(n, desvios)))
    # PD: T = c * n * W con W = 50 n
    cpd = ajustar_absoluto([n_pd * 50 * n_pd], t_pd)[0]
    teo_pd = lambda x: cpd * x * 50 * x
    informe.append("pd: T = %.3e * n*W (W=50n)   R2=%.5f  error relativo max=%.1f%%" % (cpd, r2(t_pd, teo_pd(n_pd)), 100 * error_relativo_maximo(t_pd, teo_pd(n_pd))))

    nn = np.geomspace(n.min(), n.max(), 300)
    fig, ejes = plt.subplots(1, 3, figsize=(15, 4.3))
    ejes[0].plot(n, t_r, "o", label="medido")
    ejes[0].plot(nn, teo_r(nn), "-", label="teórica: c1·n·log n + K·(a + c2·n)")
    ejes[0].set_title("Randomizado (K=200, k=4), escala lineal")
    ejes[1].loglog(n, t_r, "o", label="medido")
    ejes[1].loglog(nn, teo_r(nn), "-", label="teórica: c1·n·log n + K·(a + c2·n)")
    ejes[1].set_title("Randomizado, escala log-log")
    ejes[2].plot(n, t_g, "o", label="medido")
    ejes[2].plot(nn, teo_g(nn), "-", label="teórica: c1·n·log n")
    ejes[2].set_title("Greedy (TP1 Ej 2)")
    for e in ejes:
        e.set_xlabel("n (cantidad de elementos)")
        e.set_ylabel("tiempo [s]")
        e.legend()
        e.grid(alpha=0.3, which="both")
    fig.tight_layout()
    fig.savefig("graficos/tiempos_random_y_greedy.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(5.8, 4.2))
    ax.plot(n_pd, t_pd, "o", label="medido")
    npd = np.linspace(n_pd.min(), n_pd.max(), 200)
    ax.plot(npd, teo_pd(npd), "-", label="teórica: c·n·W  (W=50n)")
    ax.set_title("PD tradicional (TP1 Ej 3A)")
    ax.set_xlabel("n (cantidad de elementos)")
    ax.set_ylabel("tiempo [s]")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("graficos/tiempos_pd.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4.8))
    ax.loglog(n, t_g, "o", color="C0", label="Greedy medido")
    ax.loglog(nn, teo_g(nn), "--", color="C0", label="Greedy teórica c1·n·log n")
    ax.loglog(n, t_r, "s", color="C1", label="Randomizado medido")
    ax.loglog(nn, teo_r(nn), "--", color="C1", label="Randomizado teórica")
    ax.loglog(n_pd, t_pd, "^", color="C2", label="PD medido")
    npdl = np.geomspace(n_pd.min(), n_pd.max(), 100)
    ax.loglog(npdl, teo_pd(npdl), "--", color="C2", label="PD teórica c·n·W")
    ax.set_xlabel("n (cantidad de elementos)")
    ax.set_ylabel("tiempo [s]")
    ax.set_title("Comparación de tiempos: medidos y curvas teóricas (log-log)")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    fig.savefig("graficos/tiempos_comparativo.png", dpi=150)
    plt.close(fig)
    return informe


def grafico_calidad():
    filas = leer_csv("resultados/calidad.csv")
    tamanos = sorted(set(int(f["n"]) for f in filas))
    medias_g = []
    medias_r = []
    minimos_g = []
    minimos_r = []
    aciertos_r = []
    aciertos_g = []
    texto = ["n, media greedy, min greedy, media random, min random, aciertos greedy, aciertos random (de 20)"]
    sel = []
    for n in tamanos:
        sel = [f for f in filas if int(f["n"]) == n]
        rg = [float(f["ratio_greedy"]) for f in sel]
        rr = [float(f["ratio_random"]) for f in sel]
        medias_g.append(100 * statistics.mean(rg))
        medias_r.append(100 * statistics.mean(rr))
        minimos_g.append(100 * min(rg))
        minimos_r.append(100 * min(rr))
        aciertos_g.append(sum(1 for f in sel if f["greedy"] == f["optimo"]))
        aciertos_r.append(sum(1 for f in sel if f["random"] == f["optimo"]))
        texto.append("%i, %.3f%%, %.3f%%, %.3f%%, %.3f%%, %i, %i" % (n, medias_g[-1], minimos_g[-1], medias_r[-1], minimos_r[-1], aciertos_g[-1], aciertos_r[-1]))
    x = np.arange(len(tamanos))
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.plot(x, medias_g, "o-", label="Greedy (media)")
    ax.plot(x, medias_r, "s-", label="Randomizado (media)")
    ax.plot(x, minimos_g, "o--", alpha=0.6, label="Greedy (peor de 20)")
    ax.plot(x, minimos_r, "s--", alpha=0.6, label="Randomizado (peor de 20)")
    ax.set_xticks(x)
    ax.set_xticklabels([str(n) for n in tamanos])
    ax.set_xlabel("n (cantidad de elementos)")
    ax.set_ylabel("beneficio / óptimo [%]")
    ax.set_title("Calidad respecto del óptimo (20 sets por tamaño)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("graficos/calidad.png", dpi=150)
    plt.close(fig)
    return texto


def grafico_barrido():
    filas = leer_csv("resultados/barrido_iteraciones.csv")
    fig, ejes = plt.subplots(1, 2, figsize=(10.5, 4))
    sel = []
    for n in sorted(set(int(f["n"]) for f in filas)):
        sel = [f for f in filas if int(f["n"]) == n]
        it = [int(f["iteraciones"]) for f in sel]
        ejes[0].semilogx(it, [100 * float(f["ratio_medio"]) for f in sel], "o-", label="n=%i" % n)
        ejes[1].loglog(it, [float(f["t_medio"]) for f in sel], "o-", label="n=%i" % n)
    ejes[0].set_xlabel("iteraciones K")
    ejes[0].set_ylabel("beneficio / óptimo [%] (media de 20)")
    ejes[0].set_title("Calidad según K")
    ejes[1].set_xlabel("iteraciones K")
    ejes[1].set_ylabel("tiempo [s]")
    ejes[1].set_title("Tiempo según K")
    for e in ejes:
        e.legend()
        e.grid(alpha=0.3, which="both")
    fig.tight_layout()
    fig.savefig("graficos/barrido_iteraciones.png", dpi=150)
    plt.close(fig)


def main():
    lineas = grafico_tiempos() + grafico_calidad()
    grafico_barrido()
    with open("resultados/ajustes_y_resumen.txt", "w") as arch:
        arch.write("\n".join(lineas) + "\n")
    print("\n".join(lineas))


if __name__ == "__main__":
    main()
