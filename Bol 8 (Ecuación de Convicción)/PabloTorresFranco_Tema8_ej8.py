import numpy as np
import matplotlib.pyplot as plt
N,dimt=20,1000
alfa,u,dx,dt=1,1,0.5,0.01
C=u*dt/dx
s=alfa*dt/dx**2
T=np.zeros(N+1)
To=np.zeros(N+1)
Tn=np.zeros(N+1)
T[9:11] = 10 

plt.close('all')
plt.figure(1); plt.plot(T, '-r'); plt.pause(0.01)
plt.title('Ecuación de transporte. Esquema DuFort-Frankel.')
plt.xlabel('indice')
plt.ylabel('Temp')
plt.grid()

for n in range(dimt):
    for i in range(1,N):
        Tn[i]=1/(2*s+1)*(To[i]-C*(T[i+1]-T[i-1])+2*s*(T[i-1]-To[i]+T[i+1]))
        Tn[i]=0.5*(Tn[i]+T[i])
    Tn[0]=5
    Tn[N]=3
    To,T,Tn=T,Tn,To
    if n%10 == 0:
        plt.figure(1)
        plt.plot(T)
        plt.xlabel('indice')
        plt.ylabel('T')
        plt.grid()
        plt.pause(0.01)
plt.show