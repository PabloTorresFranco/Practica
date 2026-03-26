#Ejercicio 1(Entregable)
import numpy as np
xmin,xmax=-2.,4.
ninter=20
x=np.linspace(xmin,xmax,ninter+1)

def f(x):
    return x**2-3*x+np.exp(x)-2

y=f(x)
n=0

print('=============================================')
print('Miramos por intervalos')
for i in range(1,ninter+1):
    if np.sign(y[i-1])!=np.sign(y[i]):
        n+=1
        print('La raíz %d esta en el intervalo (%.2f,%.2f)' % (n,x[i-1],x[i]))

print('=============================================')