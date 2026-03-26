#Ejercicio 4
N=12669528480
prod=False
r=0
while prod==False:
    r+=1
    if r*(r+1)*(r+2)*(r+3)==N:
        prod=True
print('El producto de 4 números coinsecutivos es:',N)
print('Los números son:', r,r+1,r+2,r+3)
print('Puedes comprobarlo Xd')
