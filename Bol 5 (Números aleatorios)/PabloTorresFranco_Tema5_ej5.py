from tabulate import tabulate
import numpy as np
R = 3
r=1
a = 6
b = np.ones(a-1)
b2 = 100 * b
area = np.zeros(a-1)
errort=np.zeros(a-1)
matriz = np.zeros((len(b2), 3))
for i in range(a-1):
    b2[i] = b2[i] * 10**i
def condición(c,d,e):
    if (np.sqrt(c**2+d**2)-R)**2+e**2<=r**2:
        return 1
    else:
        return 0
for i in range(len(b2)):
    x = np.random.uniform(1, 4, int(b2[i]))
    y = np.random.uniform(-3, 4, int(b2[i]))
    z = np.random.uniform(-1, 1, int(b2[i]))
    suma = 0
    suma2 = 0
    for j in range(int(b2[i])):
        suma += condición(x[j], y[j], z[j])
        suma2+= (condición(x[j], y[j], z[j]))**2        
    area[i] = (3*7*2 / b2[i]) * suma
    errort[i] = (3*7*2/ b2[i]) * np.sqrt(suma - (suma**2)/b2[i])
    matriz[i] += [b2[i] ,area[i], errort[i]]
print(tabulate(matriz,headers=['N','A','Error'],floatfmt=(".0f",".12f",".2e"),tablefmt="pipe"))
