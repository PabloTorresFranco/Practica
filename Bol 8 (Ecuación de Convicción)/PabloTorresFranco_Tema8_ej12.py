import numpy as np
import matplotlib.pyplot as plt
N,dimt=20,1000
dx,dy,dt,alfax,alfay=0.9,0.9,0.01,0.5,0.5
sx=alfax*dt/dx**2
sy=alfay*dt/dy**2
T=np.zeros((N+1,N+1))
Tn=np.zeros((N+1,N+1))
T[9:11,9:11]=12

for n in range(dimt):
    for i in range(1, N):
        for j in range(1, N):
            Tn[i,j]=(T[i,j]+sx*(T[i-1,j]-2*T[i,j]+T[i+1,j])+sy*(T[i,j-1]-2*T[i,j]+T[i,j+1]))
    Tn[0,:]=Tn[1,:]
    Tn[:,0]=Tn[:,1]
    Tn[N,:]=Tn[N-1,:]
    Tn[:,N]=Tn[:,N-1]
    T,Tn=Tn,T
    if n%10 == 0:
        plt.clf()
        plt.pcolor(T)
        plt.colorbar(label='Temperatura')
        plt.xlabel('x')
        plt.ylabel('y')
        plt.pause(0.01)
plt.show()