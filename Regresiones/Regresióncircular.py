import numpy as np
import matplotlib.pyplot as plt

# Datos
B = np.array([0.32325,
              0.36271872,
              0.3888,
              0.42105375,
              0.455348552,
              0.485882911,
              0.51636821])

delta_Delta = np.array([0.147430748,
                        0.148614902,
                        0.160180849,
                        0.174297889,
                        0.189770082,
                        0.195181347,
                        0.203858888])

# Regresión lineal forzada al origen
m = np.sum(B * delta_Delta) / np.sum(B**2)

print(f"Pendiente (m) = {m:.6f}")

# Calcular R^2 para modelo forzado al origen
y_pred = m * B
SS_res = np.sum((delta_Delta - y_pred)**2)
SS_tot = np.sum(delta_Delta**2)
R2 = 1 - SS_res/SS_tot

print(f"R^2 = {R2:.6f}")

# Gráfica
plt.scatter(B, delta_Delta, label="Datos")
plt.plot(B, y_pred, label=f"Ajuste: y = {m:.3f}x")
plt.xlabel("B")
plt.ylabel("δ/Δ")
plt.legend()
plt.grid(True)
plt.show()