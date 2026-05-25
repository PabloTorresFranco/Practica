'Pablo Torres Franco'
'Ejercicio 4'

import numpy as np
import matplotlib.pyplot as plt


def derx(sig,x,y):
    return sig*(y-x)
def dery(r,x,y,z):
    return r*x-y-x*z
def derz(b,x,y,z):
    return x*y-b*z

#%% Método de Euler
sig,r,b=3,26.5,1
x,y,z=0,1,0
t,tmax,deltat=0,10,0.01
n=int((tmax-t)/deltat)
for i in range(n):
    t=t + deltat
    xnew=x+deltat*derx(sig,x,y)
    ynew=y+deltat*dery(r,x,y,z)
    znew=z+deltat*derz(b,x,y,z)
    x=xnew
    y=ynew
    z=znew
    plt.plot(t, x, '.', color='g',label=r'$x(t)$')
    plt.plot(t, y, '.', color='b',label=r'$y(t)$')
    plt.plot(t, z, '.', color='r',label=r'$z(t)$')
    plt.ylabel(r'$x(t),y(t),z(t)$')
    plt.xlabel(r'$t$')
    plt.title(r'Método de Euler')
plt.show()

#%%Método Runge-kuta 2º Orden
sig,r,b=3, 26.5, 1
x,y,z=0, 1, 0
t,tmax,deltat=0, 10, 0.01
n=int((tmax-t)/deltat)
for i in range(n):
    k1x=deltat*derx(sig,x,y)
    k1y=deltat*dery(r,x,y,z)
    k1z=deltat*derz(b,x,y,z)
    k2x=deltat*derx(sig,x+k1x/2,y+k1y/2)
    k2y=deltat*dery(r,x+k1x/2,y+k1y/2,z+k1z/2)
    k2z=deltat*derz(b,x+k1x/2,y+k1y/2,z+k1z/2)
    xnew=x+k2x
    ynew=y+k2y
    znew=z+k2z
    t=t + deltat
    x=xnew
    y=ynew
    z=znew
    plt.plot(t, x, '.', color='g',label=r'$x(t)$')
    plt.plot(t, y, '.', color='b',label=r'$y(t)$')
    plt.plot(t, z, '.', color='r',label=r'$z(t)$')
    plt.ylabel(r'$x(t),y(t),z(t)$')
    plt.xlabel(r'$t$')
    plt.title(r'Método de Runge-Kuta 2º Orden')
plt.show()

#%% Método Runge-Kutta 4º Orden
sig,r,b=3, 26.5, 1
x,y,z=0, 1, 0
t,tmax,deltat=0, 10, 0.01
n=int((tmax-t)/deltat)
for i in range(n):
    k1x = deltat * derx(sig, x, y)
    k1y = deltat * dery(r, x, y, z)
    k1z = deltat * derz(b, x, y, z)
    k2x = deltat * derx(sig, x + k1x/2, y + k1y/2)
    k2y = deltat * dery(r, x + k1x/2, y + k1y/2, z + k1z/2)
    k2z = deltat * derz(b, x + k1x/2, y + k1y/2, z + k1z/2)
    k3x = deltat * derx(sig, x + k2x/2, y + k2y/2)
    k3y = deltat * dery(r, x + k2x/2, y + k2y/2, z + k2z/2)
    k3z = deltat * derz(b, x + k2x/2, y + k2y/2, z + k2z/2)
    k4x = deltat * derx(sig, x + k3x, y + k3y)
    k4y = deltat * dery(r, x + k3x, y + k3y, z + k3z)
    k4z = deltat * derz(b, x + k3x, y + k3y, z + k3z)
    xnew = x + k1x/6 + k2x/3 + k3x/3 + k4x/6
    ynew = y + k1y/6 + k2y/3 + k3y/3 + k4y/6
    znew = z + k1z/6 + k2z/3 + k3z/3 + k4z/6
    t = t + deltat
    x = xnew
    y = ynew
    z = znew
    plt.plot(t, x, '.', color='g',label=r'$x(t)$')
    plt.plot(t, y, '.', color='b',label=r'$y(t)$')
    plt.plot(t, z, '.', color='r',label=r'$z(t)$')
    plt.ylabel(r'$x(t),y(t),z(t)$')
    plt.xlabel(r'$t$')
    plt.title(r'Método Runge-Kuta 4º Orden')
plt.show()