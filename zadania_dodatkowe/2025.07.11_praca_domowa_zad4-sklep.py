from math import *

def sklep(n,lista):
    prefiks = [0]*(n+1)
    najw = 0
    for i in range(n):
        if lista[i]==0:
            lista[i] = -1
        prefiks[i+1]=prefiks[i]+lista[i]
        if prefiks[i]>najw:
            najw=prefiks[i]
    return(najw)

n = int(input())
lista = list(map(int,input().split()))
print(sklep(n,lista))
