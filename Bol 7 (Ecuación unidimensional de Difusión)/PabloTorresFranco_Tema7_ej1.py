import numpy as np
import matplotlib.pyplot as plt

#%% a)extremos 0 y 10
N,dimt=20,1000
alpha,deltat,deltax=0.1,0.1,0.5
r=alpha*deltat/(deltax**2)
T=np.zeros(N+1)
Tnew=np.zeros(N+1)
for n in range(dimt):
    for i in range(1,N):
        Tnew[i]=T[i]+r*(T[i-1]-2*T[i]+T[i+1])
    Tnew[0]=0
    Tnew[N]=10
    for i in range(N+1):
        T[i]=Tnew[i]
    if n%50==0:
        plt.figure(1)
        plt.plot(T)
plt.xlabel('índice')
plt.ylabel('T')
plt.title('Apartado a) Dirichlet (T(0)=0, T(L)=10)')
plt.grid()
plt.show()

#%% b)condición inicial distinta
N,dimt=20,1000
alpha,deltat,deltax=0.1,0.1,0.5
r=alpha*deltat/(deltax**2)
T=np.zeros(N+1)
T[8:13]=6
Tnew=np.zeros(N+1)
for n in range(dimt):
    for i in range(1,N):
        Tnew[i]=T[i]+r*(T[i-1]-2*T[i]+T[i+1])
    Tnew[0]=0
    Tnew[N]=10
    for i in range(N+1):
        T[i]=Tnew[i]
    if n%50==0:
        plt.figure(2)
        plt.plot(T)
plt.xlabel('índice')
plt.ylabel('T')
plt.title('Apartado b) Diferentes condiciones iniciales')
plt.grid()
plt.show()

#%% c)foco con sin(0.5t)
N,dimt=20,1000
alpha,deltat,deltax=0.1,0.1,0.5
r=alpha*deltat/(deltax**2)
T=np.zeros(N+1)
Tnew=np.zeros(N+1)
for n in range(dimt):
    for i in range(1,N):
        Tnew[i]=T[i]+r*(T[i-1]-2*T[i]+T[i+1])
    t=n*deltat
    Tnew[0]=np.sin(0.5*t)
    Tnew[N]=10
    for i in range(N+1):
        T[i]=Tnew[i]
    if n%50==0:
        plt.figure(3)
        plt.plot(T)
plt.xlabel('índice')
plt.ylabel('T')
plt.title('Apartado c) Foco variable sin(0.5t)')
plt.grid()
plt.show()

#%% d)flujo nulo
N,dimt=20,1000
alpha,deltat,deltax=0.1,0.1,0.5
r=alpha*deltat/(deltax**2)
T=np.zeros(N+1)
T[8:13]=6
Tnew=np.zeros(N+1)
for n in range(dimt):
    for i in range(1,N):
        Tnew[i]=T[i]+r*(T[i-1]-2*T[i]+T[i+1])
    Tnew[0]=Tnew[1]
    Tnew[N]=Tnew[N-1]
    for i in range(N+1):
        T[i]=Tnew[i]
    if n%50==0:
        plt.figure(4)
        plt.plot(T)
plt.xlabel('índice')
plt.ylabel('T')
plt.title('Apartado d) condiciones de Flujo nulo ')
plt.grid()
plt.show()