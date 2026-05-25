'Pablo Torres Franco'
'Ejercicio 6'

import numpy as np
import matplotlib.pyplot as plt

def derx(y):
    return y

def dery(F, t, b, w0, x, y):
    return F*t - b*y - w0**2*x


#%%Método de Euler 
w0,F,b = 5,1,0.2
deltat,t,tmax = 0.01,0,10
x,y=1,1
n=int((tmax-t)/deltat)
tt=[t]
xx=[x]
for i in range(n):
    xnew=x+deltat*derx(y)
    ynew=y+deltat*dery(F,t,b,w0,x,y)
    t=t+deltat
    x=xnew
    y=ynew
    tt.append(t)
    xx.append(x)
    plt.plot(t,x,'.',color='g')
    plt.xlabel('t')
    plt.ylabel('x')
tmaximos = []
xmaximos = []
for i in range(1, len(xx)-1):
    if xx[i] > xx[i-1] and xx[i] > xx[i+1]:
        xmaximos.append(xx[i])
        tmaximos.append(tt[i])
        
sx,st,st2,stx=0,0,0,0
k=len(tmaximos)
for i in range(k):
    st+=tmaximos[i]
    sx+=xmaximos[i]
    stx+=xmaximos[i]*tmaximos[i]
    st2+=tmaximos[i]*tmaximos[i]
delta=st2*k-st*st
a=(stx*k-st*sx)/delta
b=(st2*sx-st*stx)/delta
l=np.linspace(0,10,n)
m=a*l+b
plt.plot(l,m,'-',color='b')

#%%Método de Runge-Kuta 4º Orden (Para que haya menor error)
w0,F,b = 5,1,0.2
deltat,t,tmax = 0.01,0,10
x,y=1,1
n=int((tmax-t)/deltat)
tt = [t]
xx = [x]
for i in range(n):
    k1x=deltat*derx(y)
    k1y=deltat*dery(F, t, b, w0, x, y)
    k2x=deltat*derx(y + k1y/2)
    k2y=deltat*dery(F, t + deltat/2, b, w0, x + k1x/2, y + k1y/2)
    k3x=deltat*derx(y + k2y/2)
    k3y=deltat*dery(F, t + deltat/2, b, w0, x + k2x/2, y + k2y/2)
    k4x=deltat*derx(y + k3y)
    k4y=deltat*dery(F, t + deltat, b, w0, x + k3x, y + k3y)
    xnew = x + k1x/6 + k2x/3 + k3x/3 + k4x/6
    ynew = y + k1y/6 + k2y/3 + k3y/3 + k4y/6
    t=t+deltat
    x=xnew
    y=ynew
    tt.append(t)
    xx.append(x)
    plt.plot(t, x, '.', color='r')
tmaximos = []
xmaximos = []
for i in range(1, len(xx)-1):
    if xx[i] > xx[i-1] and xx[i] > xx[i+1]:
        xmaximos.append(xx[i])
        tmaximos.append(tt[i])
        
sx,st,st2,stx=0,0,0,0
k=len(tmaximos)
for i in range(k):
    st+=tmaximos[i]
    sx+=xmaximos[i]
    stx+=xmaximos[i]*tmaximos[i]
    st2+=tmaximos[i]*tmaximos[i]
delta=st2*k-st*st
a=(stx*k-st*sx)/delta
b=(st2*sx-st*stx)/delta
l=np.linspace(0,10,n)
m=a*l+b
plt.plot(l,m,'-',color='b')