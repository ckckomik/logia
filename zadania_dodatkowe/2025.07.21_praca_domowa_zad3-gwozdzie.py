from math import *

def gwozdzie(n,k,lista):
    lista = sorted(lista)
    wysokosci = [0] * n
    
    for i in range(n):
        wysokosci[lista[i]] += 1

    for i in range(k):
        for j in range(0,lista[-1-i]):
            wysokosci[j] += 1
    return max(wysokosci)


nk = list(map(int,input().split()))
n = nk[0]
k = nk[1]
lista = list(map(int,input().split()))
print(gwozdzie(n,k,lista))

##n = 6
##k = 2
##lista = [3 ,3 ,2, 3 ,4 ,5]
##print(gwozdzie(n,k,lista))
##
##n = 6
##k = 1
##lista = [3 ,3 ,2, 3 ,4 ,5]
##print(gwozdzie(n,k,lista))
##
##n = 6
##k = 3
##lista = [3 ,3 ,2, 3 ,4 ,5]
##print(gwozdzie(n,k,lista))

































