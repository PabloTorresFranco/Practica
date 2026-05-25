from tabulate import tabulate
import numpy as np
R = 1.5
a = 8
b = np.ones(a-1)
b2 = 100 * b
area = np.zeros(a-1)
errort=np.zeros(a-1)
matriz = np.zeros((len(b2), 3))
# Generar número de puntos
for i in range(a-1):
    b2[i] = b2[i] * 10**i

def condición(m, n):
    if m**2 + n**2 <= R**2:
        return 1
    else:
        return 0

# Método Monte Carlo
for i in range(len(b2)):
    x = np.random.uniform(-R, R, int(b2[i]))
    y = np.random.uniform(-R, R, int(b2[i]))
    suma = 0
    suma2 = 0
    for j in range(int(b2[i])):
        suma += condición(x[j], y[j])
        suma2+= (condición(x[j], y[j]))**2        
    area[i] = ((4*R**2) / b2[i]) * suma
    errort[i] = (4*R**2/b2[i]) * np.sqrt(suma - (suma**2)/b2[i])
    matriz[i] += [b2[i] ,area[i], errort[i]]
print(tabulate(matriz,headers=['N','A','Error'],floatfmt=(".0f",".12f",".2e"),tablefmt="pipe"))