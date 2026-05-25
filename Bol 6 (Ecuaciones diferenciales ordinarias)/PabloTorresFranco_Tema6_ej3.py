'Pablo Torres Franco'
'Ejercicio 3'

import numpy as np
import matplotlib.pyplot as plt

def derx(y):
    return y

def dery(F, b, w0, w, y, x, t):
    return -b*y-w0**2*x+F*np.cos(w*t)

#%% Método de Euler
t,tmax,deltat=0,10,0.01
x,y=1,1
w0,w,F,b=10,10,1,1
n = int((tmax-t)/deltat)

for i in range(n):
    t = t + deltat
    xnew = x + deltat * derx(y)
    ynew = y + deltat * dery(F, b, w0, w, y, x, t)
    x = xnew
    y = ynew
    plt.plot(t, x, '.', color='g')
    plt.xlabel(r'Tiempo $t$')
    plt.ylabel(r'$x$')
plt.show()


#%% Método Runge-Kutta 2º Orden
t,tmx,deltat=0,10,0.01
x,y=1,1
w0,w,F,b=10,10,1,1
n = int((tmax-t)/deltat)

for i in range(n):
    k1x=deltat*derx(y)
    k1y=deltat*dery(F, b, w0, w, y, x, t)
    k2x=deltat*derx(y + k1y/2)
    k2y=deltat*dery(F, b, w0, w, y + k1y/2, x + k1x/2, t + deltat/2)
    xnew=x+k2x
    ynew=y+k2y
    t=t+deltat
    x=xnew
    y=ynew
    plt.plot(t, x, '.', color='red')
    plt.xlabel('t')
    plt.ylabel('x')
plt.show()


#%% Método Runge-Kutta 4º Orden
t,tmax,deltat=0,10,0.01
x,y=1,1
w0,w,F,b=10,10,1,1
n = int((tmax-t)/deltat)

for i in range(n):
    k1x=deltat*derx(y)
    k1y=deltat*dery(F, b, w0, w, y, x, t)
    k2x=deltat*derx(y + k1y/2)
    k2y=deltat*dery(F,b,w0,w,y+k1y/2, x + k1x/2, t + deltat/2)
    k3x=deltat*derx(y+k2y/2)
    k3y=deltat*dery(F,b,w0,w,y+k2y/2,x+k2x/2,t+deltat/2)
    k4x=deltat*derx(y + k3y)
    k4y=deltat*dery(F, b, w0, w, y + k3y, x + k3x, t + deltat)
    xnew=x+k1x/6+k2x/3+k3x/3+k4x/6
    ynew=y+k1y/6+k2y/3+k3y/3+k4y/6
    t=t+deltat
    x=xnew
    y=ynew
    plt.plot(t, x, '.', color='blue')
    plt.xlabel('t')
    plt.ylabel('x')
plt.show()