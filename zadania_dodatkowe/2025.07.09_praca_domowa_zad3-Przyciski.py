from math import *

def przyciski():
    nm=input().split()
    n=int(nm[0])
    m=int(nm[1])
    lista=list (map(int,input().split()))
    wynik=[0]*n
    
    for i in range(m):
        if lista[i]==n+1:
            for j in range(n):
                wynik[j]=max(wynik)
        else:
            wynik[lista[i]-1]+=1
    for k in wynik:
        print(k,end=' ')

przyciski()














