from math import *


def samochody(n,lista):
    wynik = 0
    prefiks=[0]*(n+1)
    for i in range(n):
        prefiks[i+1]=prefiks[i]+lista[i]
        
    for a in range(n):
        if lista[a]==0:
            suma=abs(prefiks[a]-prefiks[-1])
            wynik+=suma
    return(wynik)

n=int(input())
lista=list(map(int,input().split()))
wynik=samochody(n,lista)
print(wynik)



































