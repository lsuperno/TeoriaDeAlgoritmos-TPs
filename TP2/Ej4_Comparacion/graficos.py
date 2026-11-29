import csv
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(BASE, "resultados")
GRAF = os.path.join(BASE, "graficos")
os.makedirs(GRAF, exist_ok=True)
K_RAND = 200

SAHNI, F05, F01 = "Sahni (k=1)", "FPTAS (eps=0.5)", "FPTAS (eps=0.1)"
TP1 = ["Fuerza bruta", "Backtracking", "PD tradicional", "Prog. lineal", "Greedy"]
TP2 = [SAHNI, F05, F01, "Randomizado"]
ORDEN = TP1 + TP2
EXACTO = {"Fuerza bruta", "Backtracking", "PD tradicional", "Prog. lineal"}
ETIQUETA = {"Fuerza bruta": "Fuerza bruta (TP1)", "Backtracking": "Backtracking (TP1)",
            "PD tradicional": "PD tradicional (TP1)", "Prog. lineal": "Programación lineal (TP1)",
            "Greedy": "Greedy (TP1)", SAHNI: "Aproximado 1: Sahni (k = 1)",
            F05: "Aproximado 2: FPTAS (ε = 0,5)", F01: "Aproximado 2: FPTAS (ε = 0,1)",
            "Randomizado": "Randomizado"}
COLOR = {"Fuerza bruta": "#7f2704", "Backtracking": "#d94801", "PD tradicional": "#f16913",
         "Prog. lineal": "#fdae6b", "Greedy": "#08306b", SAHNI: "#2171b5", F05: "#6baed6",
         F01: "#9ecae1", "Randomizado": "#41ab5d"}

T, B = {}, {}
for r in csv.DictReader(open(os.path.join(BASE, "datos_tp1", "tiempos_tp1.csv"))):
    T.setdefault(r["algoritmo"], {})[int(r["n"])] = float(r["tiempo_s"])
for r in csv.DictReader(open(os.path.join(RES, "tiempos_tp2.csv"))):
    T.setdefault(r["algoritmo"], {})[int(r["n"])] = float(r["tiempo_s"])
    B.setdefault(r["algoritmo"], {})[int(r["n"])] = int(r["beneficio"])
cotas = {int(r["n"]): {k: int(v) for k, v in r.items()}
         for r in csv.DictReader(open(os.path.join(RES, "optimo_y_cotas.csv")))}
B["Greedy"] = {n: c["greedy"] for n, c in cotas.items()}
NS = sorted(cotas)


def estilo(a):
    return dict(color=COLOR[a], marker="o" if a in TP1 else "^",
                linestyle="-" if a in TP1 else "--", markersize=5, linewidth=1.6)


def ajuste_constante(ns, ts, f):
    """c tal que t ≈ c·f(n), por mínimos cuadrados sobre log t (descarta t < 1e-4)."""
    pares = [(n, t) for n, t in zip(ns, ts) if t >= 1e-4]
    return math.exp(np.mean([math.log(t) - math.log(f(n)) for n, t in pares]))


TEORICA = {
    "Fuerza bruta":   ("c · n · 2ⁿ", lambda n: n * 2 ** n),
    "Greedy":         ("c · n · log₂ n", lambda n: n * math.log2(n)),
    "PD tradicional": ("c · n · W (W = 50n)", lambda n: n * 50 * n),
    SAHNI:            ("c · n²", lambda n: n ** 2),
    F05:              ("c · n³ / ε", lambda n: n ** 3 / 0.5),
    F01:              ("c · n³ / ε", lambda n: n ** 3 / 0.1),
}
resumen, curvas = [], {}
for a in ORDEN:
    ns = sorted(T[a]); ts = [T[a][n] for n in ns]
    if a in TEORICA:
        nombre, f = TEORICA[a]
        c = ajuste_constante(ns, ts, f)
        curvas[a] = (nombre, lambda n, c=c, f=f: c * f(n))
        resumen.append(f"{a}: T(n) = {nombre}, c = {c:.3e}")
    elif a == "Randomizado":
        X = np.array([[K_RAND, K_RAND * n] for n in ns]); y = np.array(ts); w = 1 / y
        (a0, c2), *_ = np.linalg.lstsq(X * w[:, None], y * w, rcond=None)
        curvas[a] = ("K · (a + c · n)", lambda n, a0=a0, c2=c2: K_RAND * (a0 + c2 * n))
        resumen.append(f"{a}: T(n) = K·(a + c·n), K = {K_RAND}, a = {a0:.3e}, c = {c2:.3e}")
    else:  # backtracking y programación lineal: ajuste empírico a·n^k con n >= 100
        sel = [(n, t) for n, t in zip(ns, ts) if n >= 100]
        k, loga = np.polyfit([math.log(n) for n, _ in sel], [math.log(t) for _, t in sel], 1)
        curvas[a] = (f"ajuste a · n^{k:.2f} (n ≥ 100)", lambda n, A=math.exp(loga), k=k: A * n ** k)
        resumen.append(f"{a}: ajuste empírico T(n) = a·n^k (n >= 100), a = {math.exp(loga):.3e}, k = {k:.3f}")
with open(os.path.join(RES, "ajustes.txt"), "w") as fh:
    fh.write("\n".join(resumen) + "\n")
print("\n".join(resumen))

# Figura 1: todos los tiempos
fig, ax = plt.subplots(figsize=(10, 7.4))
for a in ORDEN:
    ns = sorted(T[a])
    ax.plot(ns, [T[a][n] for n in ns], label=ETIQUETA[a], **estilo(a))
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("Cantidad de elementos n (escala logarítmica)")
ax.set_ylabel("Tiempo de ejecución [s] (escala logarítmica)")
ax.set_title("Tiempos de los algoritmos del TP1 y del TP2 para los mismos tamaños de problema")
ax.grid(True, which="major", alpha=0.3)
ax.legend(title="TP1: tiempos del informe (●, continua) · TP2: medidos (▲, discontinua)",
          fontsize=8.5, title_fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, -0.11), ncol=3)
fig.tight_layout(); fig.savefig(os.path.join(GRAF, "fig1_tiempos_todos.png"), dpi=160); plt.close(fig)

# Figura 2: cada algoritmo con su curva teórica
fig, axs = plt.subplots(3, 3, figsize=(14, 11))
for ax, a in zip(axs.flat, ORDEN):
    ns = sorted(T[a]); ts = [T[a][n] for n in ns]
    ax.plot(ns, ts, linestyle="none", marker="o" if a in TP1 else "^", color=COLOR[a],
            label="informe TP1" if a in TP1 else "medido (TP2)")
    xs = np.geomspace(ns[0], ns[-1], 200)
    nombre, g = curvas[a]
    ax.plot(xs, [g(x) for x in xs], color="black", linestyle=":", linewidth=1.3, label=nombre)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_title(ETIQUETA[a], fontsize=10)
    ax.grid(True, alpha=0.3); ax.legend(fontsize=7.5, loc="upper left"); ax.tick_params(labelsize=8)
for ax in axs[2]: ax.set_xlabel("n")
for ax in axs[:, 0]: ax.set_ylabel("tiempo [s]")
fig.suptitle("Tiempos (TP1: informe; TP2: medidos) y curva teórica de ajuste de cada algoritmo (escala log-log)")
fig.tight_layout(); fig.savefig(os.path.join(GRAF, "fig2_medido_vs_teorico.png"), dpi=140); plt.close(fig)

# Figura 3: calidad y cotas
pct = lambda v, n: 100 * v / cotas[n]["optimo"]
fig, ax = plt.subplots(figsize=(10, 5.8))
ax.plot(NS, [pct(cotas[n]["cota_relajacion_lineal"], n) for n in NS], color="#636363",
        marker="s", markersize=4, linewidth=1.4, label="Cota de relajación lineal")
ax.plot(NS, [pct(cotas[n]["cota_martello_toth"], n) for n in NS], color="#252525",
        marker="D", markersize=4, linewidth=1.4, label="Cota de Martello y Toth")
for a in ["Greedy"] + TP2:
    ns = sorted(B[a])
    ax.plot(ns, [pct(B[a][n], n) for n in ns], label=ETIQUETA[a], **estilo(a))
ax.axhline(100, color="black", linewidth=0.9)
ax.text(1100, 100.03, "óptimo (100 %)", fontsize=8)
ax.set_xscale("log")
ax.set_xlabel("Cantidad de elementos n (escala logarítmica)")
ax.set_ylabel("% del beneficio óptimo")
ax.set_title("Beneficio de los aproximados y cotas superiores, relativos al óptimo")
ax.grid(True, alpha=0.3); ax.legend(fontsize=8.5, loc="lower right", ncol=2)
fig.tight_layout(); fig.savefig(os.path.join(GRAF, "fig3_calidad_y_cotas.png"), dpi=160); plt.close(fig)

