from math import *

nm=input().split()
n=int(nm[0])
m=int(nm[1])
liscie=input().split()
droga=[0]*n
wynik=-1

for i in range(m):
    liscie[i]=int(liscie[i])

for x in range(0,m):
    droga[liscie[x]-1]=1
    suma=0
    for y in range(n):
        suma+=droga[y]
    if suma==n:
        wynik=x+1
        break
        
print(wynik)









