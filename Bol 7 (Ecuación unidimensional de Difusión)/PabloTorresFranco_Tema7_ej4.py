import numpy as np
import matplotlib.pyplot as plt

#%% Apartado a) Condiciones de Dirichlet
N,dimt=20,1000
alpha,deltat,deltax=0.1,0.1,0.5
r=alpha*deltat/(deltax**2)
T=np.zeros(N+1)
T[8:13]=6
Tnew=np.zeros(N+1)
Told=np.zeros(N+1)
for i in range(N+1):
    Told[i]=T[i]
for i in range(1,N):
    Tnew[i]=T[i]+r*(T[i-1]-2*T[i]+T[i+1])
Tnew[0]=0
Tnew[N]=10
for i in range(N+1):
    T[i]=Tnew[i]
for n in range(1,dimt):
    for i in range(1,N):
        Tnew[i]=((1-2*r)*Told[i]+2*r*(T[i-1]+T[i+1]))/(1+2*r)
    Tnew[0]=0
    Tnew[N]=10
    for i in range(N+1):
        Told[i]=T[i]
        T[i]=Tnew[i]
    if n%50==0:
        plt.figure(1)
        plt.plot(T)
plt.title('Apartado a) Condiciones de Dirichlet')
plt.xlabel('índice')
plt.ylabel('T')
plt.grid()
plt.show()


#%% Apartado b) Condiciones de flujo nulo
N,dimt=20,1000
alpha,deltat,deltax=0.1,0.1,0.5
r=alpha*deltat/(deltax**2)
T=np.zeros(N+1)
T[8:13]=6
Tnew=np.zeros(N+1)
Told=np.zeros(N+1)
for i in range(N+1):
    Told[i]=T[i]
for i in range(1,N):
    Tnew[i]=T[i]+r*(T[i-1]-2*T[i]+T[i+1])
Tnew[0]=Tnew[1]
Tnew[N]=Tnew[N-1]
for i in range(N+1):
    T[i]=Tnew[i]
for n in range(1,dimt):
    for i in range(1,N):
        Tnew[i]=((1-2*r)*Told[i]+2*r*(T[i-1]+T[i+1]))/(1+2*r)
    Tnew[0]=Tnew[1]
    Tnew[N]=Tnew[N-1]
    for i in range(N+1):
        Told[i]=T[i]
        T[i]=Tnew[i]
    if n%50==0:
        plt.figure(2)
        plt.plot(T)
plt.title('Apartado b) Condiciones de flujo nulo')
plt.xlabel('índice')
plt.ylabel('T')
plt.grid()
plt.show()