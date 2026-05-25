import numpy as np
import matplotlib.pyplot as plt

N,dimt=25,2000
u,dx,dt=0.5,0.9,0.05
C=u*dt/dx
T=np.zeros(N+1)
To=np.zeros(N+1)
Tn=np.zeros(N+1)
T[9:11] = 10 

plt.close('all')
plt.figure(1); plt.plot(T, '-r'); plt.pause(0.01)
plt.title('Ecuación de convección. Esquema Dufort-Frankel.')
plt.grid()
plt.xlabel('indice')
plt.ylabel('T')

for n in range(dimt):
    for i in range(1,N):
        Tn[i]=To[i]-C*(T[i+1]-T[i-1])
        Tn[i]=0.5*(Tn[i]+T[i])
    Tn[0]=T[N]
    Tn[N]=T[N-1]
    To,T,Tn=T,Tn,To
    if n%10 == 0:
        plt.figure(1)
        plt.plot(T)
        plt.xlabel('indice')
        plt.ylabel('T')
        plt.grid()
        plt.pause(0.01)
plt.show()