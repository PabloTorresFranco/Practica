import numpy as np
import matplotlib.pyplot as plt

#%% Ejercicio 8
N,dimt=20,1000
alpha,deltat,deltax=0.1,0.1,0.5
b=0.5 
s=alpha*deltat/(deltax**2)

#%% Runge-Kutta 4ºOrden (mayor precisión)
Tedo=np.zeros(dimt+1)
Vedo=np.zeros(dimt+1)
Tedo[0]=1.5
Vedo[0]=0.1
def f1(T,V):
    return V
def f2(T,V):
    return -b*V-T
for n in range(dimt):
    k1T=deltat*f1(Tedo[n],Vedo[n])
    k1V=deltat*f2(Tedo[n],Vedo[n])
    k2T=deltat*f1(Tedo[n]+0.5*k1T,Vedo[n]+0.5*k1V)
    k2V=deltat*f2(Tedo[n]+0.5*k1T,Vedo[n]+0.5*k1V)
    k3T=deltat*f1(Tedo[n]+0.5*k2T,Vedo[n]+0.5*k2V)
    k3V=deltat*f2(Tedo[n]+0.5*k2T,Vedo[n]+0.5*k2V)
    k4T=deltat*f1(Tedo[n]+k3T,Vedo[n]+k3V)
    k4V=deltat*f2(Tedo[n]+k3T,Vedo[n]+k3V)
    Tedo[n+1]=Tedo[n]+(k1T+2*k2T+2*k3T+k4T)/6
    Vedo[n+1]=Vedo[n]+(k1V+2*k2V+2*k3V+k4V)/6

#%% Ecuación de difusión
T=np.zeros(N+1)
Tnew=np.zeros(N+1)
for n in range(dimt):
    T[0]=Tedo[n]
    T[N//2]=5
    T[N//2+1]=5
    T[N]=T[N-1]
    for i in range(1,N):
        Tnew[i]=T[i]+s*(T[i-1]-2*T[i]+T[i+1])
    Tnew[0]=Tedo[n]
    Tnew[N//2]=5
    Tnew[N//2+1]=5
    Tnew[N]=Tnew[N-1]
    for i in range(N+1):
        T[i]=Tnew[i]
    if n%50==0:
        plt.figure(1)
        plt.plot(T)
plt.xlabel('índice')
plt.ylabel('T')
plt.title('Ecuación de difusión')
plt.grid()
plt.show()