from math import *

def chomiki(lista):
    pocz,kon=list(map(int,input().split()))
    najm = 5
    for i in range(pocz-1,kon):
        if lista[i]<najm:
            najm=lista[i]
    return(najm)

#Nie wiem jak uzyc prefiksu w tym zadaniu

chomiczki,przedzialy=list(map(int,input().split()))
lista=list(map(int,input().split()))

for i in range(przedzialy):
    print(chomiki(lista))




