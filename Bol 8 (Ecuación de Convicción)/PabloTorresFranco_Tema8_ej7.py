import numpy as np
import matplotlib.pyplot as plt
N,dimt=20,5000
alfa,u,dx,dt=1,1,0.5,0.01
C=u*dt/dx
s=alfa*dt/dx**2
T=np.zeros(N+1)
Tn=np.zeros(N+1)
T[9:11]=10

plt.close('all')
plt.figure(1); plt.plot(T, '-r'); plt.pause(0.01)
plt.title('Ecuación de transporte. Esquema Upwind')
plt.xlabel('indice')
plt.ylabel('T')
plt.grid()

for n in range(dimt):
    for i in range(1,N):
        Tn[i]=T[i]-C*(T[i]-T[i-1])+s*(T[i-1]-2*T[i]+T[i+1])
    Tn[0]=0
    Tn[N]=5
    T,Tn=Tn,T
    if n%20 == 0:
        plt.figure(1)
        plt.plot(T)
        plt.xlabel('indice')
        plt.ylabel('T')
        plt.grid()
        plt.pause(0.01)
plt.show()