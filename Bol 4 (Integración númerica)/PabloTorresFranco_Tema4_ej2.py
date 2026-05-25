import numpy as np
def f(p):
    f=1/(1+p**2)
    return f
x=np.linspace(1,3,6)
l=len(x)
h=(x[l-1]-x[0])/(l-1)
suma=0
for i in range(1,l-1):
    suma+=f(x[i])
sumat=h*suma
integ=(h/2)*(f(x[0])+f(x[-1]))+sumat
print('Regla del trapecio compuesto (5 subintervalos)')
print(f'El resultado para la integral I es {integ:.7f}')