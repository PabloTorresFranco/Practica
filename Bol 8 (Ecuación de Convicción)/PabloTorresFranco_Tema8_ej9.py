import numpy as np
import matplotlib.pyplot as plt
from numpy.linalg import inv as inv
N,dimt=20,1000
alfa,u,dx,dt=1,1,0.5,0.01
C=u*dt/dx
s=alfa*dt/dx**2 
A=np.zeros([N+1,N+1])
T=np.zeros(N-1) 
a,b=3,5 #a y b son las condiciones de frontera de Dirichlet
T=np.hstack([a,T,b])
Tn=np.zeros(N+1)
T[9:11]=10

plt.close('all')
plt.figure(1); plt.plot(T, '-r'); plt.pause(0.01)
plt.title('Ecuación de transporte. Esquema completamente implícito.')
plt.xlabel('indice')
plt.ylabel('Temp')
plt.grid()


for n in range(dimt):
    for i in range(N+1):
        if i==0 or i==N:
            A[i,i]=1
        else:
            A[i,i-1]=-s-0.5*C
            A[i,i]=2*s+1
            A[i,i+1]=-s+0.5*C
    Tn = np.dot(inv(A), T)
    T,Tn=Tn,T
    if n%20 == 0:
        plt.figure(1)
        plt.plot(T)
        plt.xlabel('indice')
        plt.ylabel('T')
        plt.grid()
        plt.pause(0.001)
plt.show()
