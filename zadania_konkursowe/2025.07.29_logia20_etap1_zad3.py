from math import *

def ile(n):
    szybkosc = 1
    lista = [-1,3,-1,3,-1,3]
    ktory_sz = 1
    ktory_bok = 2

    for i in range(1,n):
        if i%12 ==0:
            szybkosc -= 9
        szybkosc += lista[i%6]

    return szybkosc 
            
print(ile(4))
print(ile(14))
print(ile(100))
print(ile(1000))
































