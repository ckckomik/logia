from math import *

def kolarz(n,lista):
    prefiks=[0]*(n+1)
    for i in range(n):
        prefiks[i+1]=prefiks[i]+lista[i]
    return(max(prefiks))

n=int(input())
lista=list(map(int,input().split()))
print(kolarz(n,lista))
