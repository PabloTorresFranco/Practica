import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize

# ----------------------------
# 1. Cargar datos
# ----------------------------
data = np.loadtxt("Regresiónexponencial.txt")

x = data[:, 0]
y = data[:, 1]

# Eliminar y <= 0 si quieres
mask = y > 0
x = x[mask]
y = y[mask]

# ----------------------------
# 2. Definir función exponencial
# ----------------------------
def modelo(params, x):
    A, B = params
    return A * np.exp(B * x)

# ----------------------------
# 3. Función a minimizar (Suma de cuadrados)
# ----------------------------
def error(params, x, y):
    return np.sum((y - modelo(params, x))**2)

# ----------------------------
# 4. Valores iniciales razonables
# ----------------------------
A0 = y[0]
B0 = 0.1
params0 = [A0, B0]

# ----------------------------
# 5. Minimización
# ----------------------------
resultado = minimize(error, params0, args=(x, y))

A, B = resultado.x

print("Parámetros del ajuste exponencial (mínimos cuadrados reales):")
print(f"A = {A}")
print(f"B = {B}")

# ----------------------------
# 6. Graficar
# ----------------------------
x_fit = np.linspace(min(x), max(x), 200)
y_fit = modelo([A, B], x_fit)

plt.scatter(x, y, label="Datos")
plt.plot(x_fit, y_fit, 'r--', label="Ajuste exponencial")
plt.legend()
plt.xlabel("x")
plt.ylabel("y")
plt.show()








