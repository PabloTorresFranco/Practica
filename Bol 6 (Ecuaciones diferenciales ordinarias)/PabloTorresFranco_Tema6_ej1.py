'Pablo Torres Franco'
'Ejercicio 1'
import numpy as np
import matplotlib.pyplot as plt

def der(r,k,P):
    return r*P*(1-P/k)

#%%Método de Euler
t,tmax,deltat=0,10,0.01
r,k=1,1
x=10
n=int((tmax-t)/deltat)
for i in range(n):
    t=t+deltat
    xnew=x+deltat*der(r,k,x)
    x=xnew
    plt.plot(t,x,'.',color='g')
    plt.xlabel(r'$t$')
    plt.ylabel(r'$P(t)$')
    plt.title(r'Método de Euler')
plt.show()
#%%Método Runge-Kuta 2º Orden
t,tmax,deltat=0,10,0.01
r,k=1,1
x=10
n=int((tmax-t)/deltat)
for i in range(n):
    t=t+deltat
    k1=deltat*der(r,k,x)
    k2=deltat*der(r,k,x+k1/2)
    xnew=x+k2
    x=xnew
    plt.plot(t,x,'.',color='red')
    plt.xlabel(r'$t$')
    plt.ylabel(r'$P(t)$')
    plt.title(r'Método de Runge-Kuta 2º Orden')
plt.show()

#%%Método Runge-Kuta 4º Orden
t,tmax,deltat=0,10,0.01
r,k=1,1
x=10
n=int((tmax-t)/deltat)
for i in range(n):
    t=t+deltat
    k1=deltat*der(r,k,x)
    k2=deltat*der(r,k,x+k1/2)
    k3=deltat*der(r,k,x+k2/2)
    k4=deltat*der(r,k,x+k3)
    xnew=x+k1/6.+k2/3.+k3/3.+k4/6.
    x=xnew
    plt.plot(t,x,'.', color='blue')
    plt.xlabel(r'$t$')
    plt.ylabel(r'$P(t)$')
    plt.title(r'Método de Runge-Kuta 4º Orden')
plt.show()