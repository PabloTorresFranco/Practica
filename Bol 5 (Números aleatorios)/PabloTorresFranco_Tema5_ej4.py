from tabulate import tabulate
import numpy as np
import random as rd
R = 1.66
a = 8
b = np.ones(a-1)
b2 = 100 * b
area = np.zeros(a-1)
errort=np.zeros(a-1)
matriz = np.zeros((len(b2), 3))
for i in range(a-1):
    b2[i] = b2[i] * 10**i
def condición(m, n, l):
    if m**2 + n**2 + l**2<= R**2:
        return 1
    else:
        return 0
#------------------------
#'Hecho con Numpy (np.random) comentado con Diego el Viernes 20 de Marzo a las 10:00 A.M'
#------------------------
for i in range(len(b2)):
    x = np.random.uniform(-R, R, int(b2[i]))
    y = np.random.uniform(-R, R, int(b2[i]))
    z = np.random.uniform(-R, R, int(b2[i]))
    suma = 0
    suma2 = 0
    for j in range(int(b2[i])):
        suma += condición(x[j], y[j], z[j])
        suma2+= (condición(x[j], y[j], z[j]))**2        
    area[i] = (8*R**3 / b2[i]) * suma
    errort[i] = (8*R**3/ b2[i]) * np.sqrt(suma - (suma**2)/b2[i])
    matriz[i] += [b2[i] ,area[i], errort[i]]
valr=(4/3)*np.pi*R**3
print(valr-area[-1])
print(tabulate(matriz,headers=['N','A','Error'],floatfmt=(".0f",".12f",".2e"),tablefmt="pipe"))
print(f'Valor real = {valr:.12f}')