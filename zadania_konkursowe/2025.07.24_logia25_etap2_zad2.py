from math import *

def oswietlenie():
    a,b = list(map(int,input().split()))
    lista = list(map(int,input().split()))
    zapalono = 0
    zgaszono = 0
    czy_zapalone = False
    for i in range(len(lista)):
        if lista[i] < a and czy_zapalone == False:
            czy_zapalone = True
            zapalono += 1
        elif lista[i] > b and czy_zapalone == True:
            czy_zapalone = False
            zgaszono += 1

    return (zapalono,zgaszono)

print(*oswietlenie())


# 0 0 
# 0 0 0 0 0 0 0 






























