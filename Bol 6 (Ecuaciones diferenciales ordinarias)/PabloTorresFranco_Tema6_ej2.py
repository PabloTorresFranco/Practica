'Pablo Torres Franco'
'Ejercicio 2'

import numpy as np
import matplotlib.pyplot as plt

def derx(y):
    return y

def dery(x, w0):
    return -(w0**2)*x

#%%Método de Euler
t,tmax,deltat=0,10,0.1
x,y=1,1
w0=1
n=int((tmax-t)/deltat)


for i in range(n):
    t = t + deltat
    xnew = x + deltat * derx(y)
    ynew = y + deltat * dery(x, w0)
    x = xnew
    y = ynew
    plt.plot(t, x, '.', color='g')
    plt.xlabel(r'Tiempo $t$')
    plt.ylabel(r'$x$')
plt.show()
#%%Método Runge-Kuta 2º Orden.
t,tmax,deltat=0,10,0.1
x,y=1,1
w0=1
n=int((tmax-t)/deltat)

for i in range(n):
    t = t + deltat
    k1x = deltat * derx(y)
    k1y = deltat * dery(x, w0)
    k2x = deltat * derx(y + k1y/2)
    k2y = deltat * dery(x + k1x/2, w0)
    xnew = x + k2x
    ynew = y + k2y
    x = xnew
    y = ynew
    plt.plot(t, x, '.', color='red')
    plt.xlabel('t')
    plt.ylabel('x')
plt.show()
#%%Método Runge-Kuta 4ºOrden
t,tmax,deltat=0,10,0.1
x,y=1,1
w0=1
n=int((tmax-t)/deltat)

for i in range(n):
    t = t + deltat
    k1x = deltat * derx(y)
    k1y = deltat * dery(x, w0)
    k2x = deltat * derx(y + k1y/2.)
    k2y = deltat * dery(x + k1x/2., w0)
    k3x = deltat * derx(y + k2y/2.)
    k3y = deltat * dery(x + k2x/2., w0)
    k4x = deltat * derx(y + k3y)
    k4y = deltat * dery(x + k3x, w0)
    xnew = x + k1x/6. + k2x/3. + k3x/3. + k4x/6.
    ynew = y + k1y/6. + k2y/3. + k3y/3. + k4y/6.
    x = xnew
    y = ynew
    plt.plot(t, x, '.', color='blue')
    plt.xlabel('t')
    plt.ylabel('x')
plt.show()
    
    
