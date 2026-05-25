import numpy as np
import matplotlib.pyplot as plt

N,dimt=20,1000
u,dx,dt=0.1,0.1,0.01
C=u*dt/dx
T=np.zeros(N+1)
Tn=np.zeros(N+1)
T[9:11]=10 

plt.close('all')
plt.figure(1); plt.plot(T, '-r'); plt.pause(0.01)
plt.title('Ecuación de convección. Esquema FTCS')
plt.grid()
plt.xlabel('indice')
plt.ylabel('T')

for n in range(dimt):
    for i in range(1,N):
        Tn[i]=T[i]-0.5*C*(T[i+1]-T[i-1])
    Tn[0]=Tn[1]    
    Tn[N]=Tn[N-1]
    T,Tn=Tn,T
    if n%10 == 0:
        plt.figure(1)
        plt.plot(T)
        plt.xlabel('indice')
        plt.ylabel('T')
        plt.grid()
        plt.pause(0.01)
plt.show()