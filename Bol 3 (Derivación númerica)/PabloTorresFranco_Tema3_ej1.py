#Ejercicio 1
import numpy as np
#En concreto esta funcion las derivadas nos dan igual porque es una exponencial con x en el exponente por lo que la derivada es igual a ella misma.
n=np.array([3,4,5])
x0=0.5
def f(x):
    f=np.exp(x)
    return f
def factorial(a):
        k=1
        for i in range(1,a+1):
            k=k*i
        return k
def mclaurin(c,d):
    suma=0
    for j in range(n[c]+1):
        suma+=d**j/factorial(j)
    return suma
for m in range(len(n)):
    print(f'n={n[m]:.0f}: {mclaurin(m,x0):.7f}')