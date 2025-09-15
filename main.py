# ============================
# FUNCIONES DEFINIDAS POR PARTES EN INGENIERÍA QUÍMICA
# ============================

import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# 1) U(Re): coeficiente global de transferencia vs Reynolds
# ----------------------------
k1 = 1.2e-4  # W/m^2-K por unidad de Re (valor ilustrativo)
k2 = 3.0e-5  # coeficiente para tramo turbulento (ilustrativo)

Re1 = np.linspace(100, 2099, 400)
Re2 = np.linspace(2100, 2.0e4, 600)
U1 = k1 * Re1
U2 = k2 * Re2**0.8

plt.figure()
plt.plot(Re1, U1, label="U = k1 * Re  (laminar)")
plt.plot(Re2, U2, label="U = k2 * Re^0.8  (turbulento)")
plt.axvline(2100, linestyle="--", label="Transición Re≈2100")
plt.xlabel("Reynolds, Re")
plt.ylabel("U (unidades ilustrativas)")
plt.title("Coeficiente global de transferencia de calor U(Re)")
plt.legend()
plt.grid(True)
plt.show()

# ----------------------------
# 2) -rA(CA): velocidad de reacción con inhibición
# ----------------------------
k = 0.8        # 1/s (ilustrativo)
alpha = 0.7    # 1/concentración (ilustrativo)
Ccrit = 1.2    # mol/L

C1 = np.linspace(0, Ccrit, 300, endpoint=False)
C2 = np.linspace(Ccrit, 5, 400)
r1 = k * C1
r2 = (k * C2) / (1 + alpha * C2)

plt.figure()
plt.plot(C1, r1, label="-rA = k * CA  (CA < Ccrit)")
plt.plot(C2, r2, label="-rA = k*CA / (1 + α CA)  (CA ≥ Ccrit)")
plt.axvline(Ccrit, linestyle="--", label="Ccrit")
plt.xlabel("Concentración CA (mol/L)")
plt.ylabel("Velocidad de reacción -rA (1/s * mol/L)")
plt.title("Velocidad de reacción con inhibición por concentración")
plt.legend()
plt.grid(True)
plt.show()

# ----------------------------
# 3) k(T): conductividad térmica según fase (líquido/vapor)
# ----------------------------
T_eb = 373.15  # K, punto de ebullición ilustrativo
Tliq = np.linspace(300, T_eb, 300, endpoint=False)
Tvap = np.linspace(T_eb, 500, 300)

# Supongamos aproximaciones lineales distintas en cada fase
k_liq = 0.55 + 1.2e-3 * (Tliq - 300)
k_vap = 0.025 + 2.5e-4 * (Tvap - T_eb)

plt.figure()
plt.plot(Tliq, k_liq, label="k_liq(T), T < Teb")
plt.plot(Tvap, k_vap, label="k_vap(T), T ≥ Teb")
plt.axvline(T_eb, linestyle="--", label="Teb")
plt.xlabel("Temperatura (K)")
plt.ylabel("k (W/m·K)")
plt.title("Conductividad térmica según fase")
plt.legend()
plt.grid(True)
plt.show()

# ----------------------------
# 4) H(Q): curva de bomba centrífuga
# ----------------------------
Hmax = 60.0   # m
a = 58.0
b = 0.08
Qmax = np.sqrt(a/b)  # donde H ≈ 0 en el tramo parabólico

Q1 = np.array([0.0])
H1 = np.array([Hmax])
Q2 = np.linspace(1e-6, Qmax, 400)  # evitar exactamente cero
H2 = a - b * Q2**2

plt.figure()
plt.plot(Q1, H1, marker="o", linestyle="", label="Altura en cierre (Q=0)")
plt.plot(Q2, H2, label="H = a - b Q^2  (0 < Q < Qmax)")
plt.axhline(0, linestyle="--")
plt.xlabel("Caudal Q (m^3/h)")
plt.ylabel("Altura H (m)")
plt.title("Curva de bomba centrífuga (esbozo)")
plt.legend()
plt.grid(True)
plt.show()

# ----------------------------
# 5) Cd(Re): coeficiente de arrastre por tramos
# ----------------------------
Re_a = np.linspace(0.1, 1, 200)
Re_b = np.linspace(1, 1000, 400)
Re_c = np.linspace(1000, 3e4, 400)

Cd_a = 24.0 / Re_a
Cd_b = (24.0 / Re_b) * (1 + 0.15 * Re_b**0.687)
Cd_c = np.full_like(Re_c, 0.44)

plt.figure()
plt.plot(Re_a, Cd_a, label="Cd = 24/Re (Stokes)")
plt.plot(Re_b, Cd_b, label="Cd = 24/Re(1+0.15 Re^0.687)")
plt.plot(Re_c, Cd_c, label="Cd ≈ 0.44 (turbulento)")
plt.axvline(1, linestyle="--")
plt.axvline(1000, linestyle="--")
plt.xscale("log")
plt.yscale("log")
plt.xlabel("Reynolds (log)")
plt.ylabel("Cd (log)")
plt.title("Coeficiente de arrastre de partículas por régimen")
plt.legend()
plt.grid(True, which="both")
plt.show()
