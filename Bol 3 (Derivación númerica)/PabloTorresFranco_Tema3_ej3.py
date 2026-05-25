#Ejercicio 3(Entregable)
import numpy as np
x=np.array([0.6,0.7,0.8,0.9,1.0])
phi=np.array([1.24110,1.40917,1.66863,2.07301,2.71828])
#Ecuacion 10(h=0,1 y 0,2)
#%%   #h=0.1
h01=(phi[3]-phi[1])/(2*(x[3]-x[2]))
print(f'ec10, h=0.1 = {h01:.5f}')

#%%    #=0.2
h02=(phi[4]-phi[0])/(2*(x[4]-x[2]))
print(f'ec10, h=0.2 = {h02:.5f}')

#%% #Ecuación 15 (h=0.1)
h01ec15=(-phi[4] + 8*phi[3] -8*phi[1] + phi[0])/(12*(x[3]-x[2]))
print(f'ec15, h=0.1 = {h01ec15:.5f}')