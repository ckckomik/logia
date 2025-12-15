from math import *

def kolejka():
    k = int(input())
    uczniowie = list(map(int,input().split()))
    idxy = []
    i = 0
    for u in uczniowie:
        idxy.append([u,i])
        i += 1
    idxy = sorted(idxy,key=lambda x: x[0])
    wynik = [0,10 ** 10]
    for i in range(len(uczniowie)-k+1):
        if idxy[i][1] == 10:
            x = 1
        if idxy[i + k - 1][0] == idxy[i][0]:
            kandydat = abs(idxy[i+k-1][1] - idxy[i][1]) + 1
            if wynik[1] > kandydat:
                wynik = [idxy[i][1] + 1,kandydat] 
    print(*wynik)


kolejka()


























