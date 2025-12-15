from math import *

def gwozdzie(n,k,lista):
##    posortowana = sorted(lista)
##    print(posortowana)
    ile = [0] * (n)
    najw = 0
    idx = 0
    for i in lista:
        ile[i] +=1
        if ile[i] > najw:
            najw = ile[i]
            idx = i
    print(ile)
    print(najw)
    print(idx)




n,k = list(map(int,input().split()))
lista = list(map(int,input().split()))
gwozdzie(n,k,lista)
