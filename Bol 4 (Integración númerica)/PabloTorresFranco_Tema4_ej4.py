import numpy as np
a = 0
b = 1.35
def f(z):
    return z**3 - 3*z**2 - z + 3
tol = 1e-8
r=int(-np.log10(tol))
j = 2
def trapcomp(j):
    x = np.linspace(a, b, j)
    h = (x[-1] - x[0]) / (len(x) - 1)
    suma = np.sum(f(x[1:-1]))
    integ = (h/2)*(f(x[0]) + f(x[-1])) + h*suma
    return integ
tole = False
while not tole:
    d = trapcomp(j)
    c = trapcomp(j + 1)
    if np.abs(c-d) < tol:
        tole = True
    else:
        j += 1
print('Regla del trapecio compuesta')
print(f'La integral entre {a = :.5f} y {b = :.5f} es {trapcomp(j+1):.{r+1}f}')
print(f'La diferencia es {(trapcomp(j+1)-trapcomp(j)):.2e}')
print('El resultado fue obtenido con n =',j+1)