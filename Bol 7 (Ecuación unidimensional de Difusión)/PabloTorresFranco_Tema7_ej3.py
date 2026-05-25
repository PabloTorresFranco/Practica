import numpy as np
import matplotlib.pyplot as plt

#%% Apartado a) Condiciones de Dirichlet
N,dimt=20,1000
alpha,deltat,deltax=0.1,0.1,0.5
r=alpha*deltat/(deltax**2)
T=np.zeros(N+1)
T[8:13]=6
Tnew=np.zeros(N+1)
for n in range(dimt):
    for i in range(2,N-1):
        Tnew[i]=T[i]+r*(-(1/12)*T[i-2]+(4/3)*T[i-1]-2.5*T[i]+(4/3)*T[i+1]-(1/12)*T[i+2])
    Tnew[0]=0
    Tnew[N]=10
    Tnew[1]=Tnew[0]
    Tnew[N-1]=Tnew[N]
    for i in range(N+1):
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
for n in range(dimt):
    for i in range(2,N-1):
        Tnew[i]=T[i]+r*(-(1/12)*T[i-2]+(4/3)*T[i-1]-2.5*T[i]+(4/3)*T[i+1]-(1/12)*T[i+2])
    Tnew[0]=Tnew[2]
    Tnew[1]=Tnew[2]
    Tnew[N]=Tnew[N-2]
    Tnew[N-1]=Tnew[N-2]
    for i in range(N+1):
        T[i]=Tnew[i]
    if n%50==0:
        plt.figure(2)
        plt.plot(T)
plt.title('Apartado b) Condiciones de flujo nulo')
plt.xlabel('índice')
plt.ylabel('T')
plt.grid()
plt.show()