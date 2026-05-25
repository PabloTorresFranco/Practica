import numpy as np
import matplotlib.pyplot as plt
from numpy.linalg import inv as inv
N,dimt=20,1000
u,dx,dt=1,0.4,0.001
C=u*dt/dx
a,b=0,0 #a y b son las condiciones de frontera de Dirichlet
T=np.zeros(N-1)
T[9:11] = 10 
A=np.zeros([N+1, N+1])
B=np.hstack([a,T,b])

plt.close('all')
plt.figure(1); plt.plot(T, '-r'); plt.pause(0.01)
plt.title('Ecuación de convección. Esquema Crank-Nicolson.')
plt.xlabel('indice')
plt.ylabel('T')
plt.grid()

for n in range(dimt):
    for i in range(N+1):
        if i==0 or i==N:
            A[i,i]=1
        else:
            A[i,i-1]=-0.25*C
            A[i,i]=1
            A[i,i+1]=0.25*C
    for i in range(len(B)):
        if i==0:
            B[i]=a
        elif i==N:
            B[i]=b
        else:
            B[i]=0.25*C*B[i-1]+B[i]-0.25*C*B[i+1]
    Tn=np.dot(inv(A), B)
    B=np.copy(Tn)
    if n%20 == 0:
        plt.figure(1)
        plt.plot(B)
        plt.xlabel('indice')
        plt.ylabel('T')
        plt.grid()
        plt.pause(0.01)
plt.show()