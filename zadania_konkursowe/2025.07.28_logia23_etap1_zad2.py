from math import *

def trojkat():
    n,p = list(map(int,input().split()))
    suma = 0
    for i in range(1,n+1):
        suma += i

    ile = n + 1
    
    while suma % p != 0:
        suma += ile
        
        if suma % p != 0:
            ile += 1

    return ile

print(trojkat())


































