import numpy as np
import matplotlib.pyplot as plt
from numpy.linalg import inv
N,dimt=20,1000
dx,dy,dt,alfax,alfay=0.9,0.9,0.01,0.5,0.5
sx=alfax*dt/dx**2
sy=alfay*dt/dy**2
X=np.zeros((N+1,N+1))
Y=np.zeros((N+1,N+1))
T=np.zeros((N+1,N+1))
Ti=np.zeros((N+1,N+1))
T[9:11,9:11]=12

for i in range(N+1):
    if i == 0 or i == N:
        X[i,i]=1
        Y[i,i]=1
    else:
        X[i,i-1]=-sx
        X[i,i]=1+2*sx
        X[i,i+1]=-sx
        Y[i,i-1] =-sy
        Y[i,i]=1 + 2*sy
        Y[i,i+1]=-sy
Xinv = inv(X)
Yinv = inv(Y)

for n in range(dimt):
    for i in range(1, N):
        for j in range(1, N):
            Ti[i,j]=(sy*T[i,j-1]+(1-2*sy)*T[i,j]+sy*T[i,j+1])
    Tn = Xinv @ Ti
    T, Tn =Tn, T 
    for i in range(1, N):
        for j in range(1, N):
            Ti[i,j]=(sx*T[i-1,j]+(1-2*sx)*T[i,j]+sx*T[i+1,j])
    Tn = Yinv @ Ti
    Tn[0,:]=Tn[1,:]
    Tn[:,0]=Tn[:,1]
    Tn[N,:]=Tn[N-1,:]
    Tn[:,N]=Tn[:,N-1]
    T, Tn =Tn, T 
    if n % 10 == 0:
        plt.clf()
        plt.title(f'Ecuación de difusión 2D')
        plt.pcolor(T)
        plt.colorbar(label='Temperatura')
        plt.xlabel('x')
        plt.ylabel('y')
        plt.pause(0.01)
plt.show()
