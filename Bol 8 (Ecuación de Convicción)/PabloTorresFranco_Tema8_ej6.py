import numpy as np
import matplotlib.pyplot as plt
N,dimt=20,1000
alfa,u,dx,dt=1,1,0.5,0.001
s=alfa*dt/dx**2
C=u*dt/dx
a,b=5,2 #a y b son las condiciones de frontera de Dirichlet
T=np.zeros(N+1)
Tn=np.zeros(N+1)
T[9:11]=10

plt.close('all')
plt.figure(1); plt.plot(T, '-r'); plt.pause(0.01)
plt.title('Ecuación de transporte. Esquema FTCS')
plt.xlabel('indice')
plt.ylabel('Temp')
plt.grid()

for n in range(dimt):
    for i in range(1,N):
        Tn[i]=T[i]-C/2*(T[i+1]-T[i-1])+s*(T[i-1]-2*T[i]+T[i+1])
    Tn[0]=a
    Tn[N]=b
    T,Tn=Tn,T
    if n%20 == 0:
        plt.figure(1)
        plt.plot(T)
        plt.xlabel('indice')
        plt.ylabel('T')
        plt.grid()
        plt.pause(0.01)
plt.show()
