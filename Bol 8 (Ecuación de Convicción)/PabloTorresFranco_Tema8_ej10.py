import numpy as np
import matplotlib.pyplot as plt
from numpy.linalg import inv as inv
N,dimt=50,2000
alfa,u,dx,dt=1,1,0.4,0.01
C=u*dt/dx
s=alfa*dt/dx**2
a,b=5,3 #a y b son las condiciones de frontera de Dirichlet
T=np.zeros(N-1)
A=np.zeros([N+1, N+1])
B=np.hstack([a,T,b])
T[9:11]=10

plt.close('all')
plt.figure(1); plt.plot(T, '-r'); plt.pause(0.01)
plt.title('Ecuación de transporte. Esquema Crank-Nicolson.')
plt.xlabel('indice')
plt.ylabel('Temp')
plt.grid()

for n in range(dimt):
    for i in range(N+1):
        if i==0 or i==N:
            A[i,i]=1
        else:
            A[i,i-1]=-s/2-C/4
            A[i,i]=1+s
            A[i,i+1]=C/4-s/2
    for i in range(len(B)):
        if i==0:
            B[i]=a
        elif i==N:
            B[i]=b
        else:
            B[i]=(C/4+s/2)*B[i-1]+(1-s)*B[i]+(-C/4+s/2)*B[i+1]
    Tn = np.dot(inv(A), B)
    B,Tn=Tn,B
    if n%10 == 0:
        plt.figure(1)
        plt.plot(B)
        plt.xlabel('indice')
        plt.ylabel('T')
        plt.grid()
        plt.pause(0.001)
plt.show()