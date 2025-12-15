from math import *

def dzielniki(a,b):
    liczba_dz = [2] * 1_000_001
    liczba_dz[0] = 0
    liczba_dz[1] = 1
    wynik = 0

    for i in range(2,int(sqrt(1_000_000)) + 1):
        if liczba_dz[i] == 2:
            liczba_dz[i * i] += 1

    for i in range(a, b + 1):
        if liczba_dz[i] == 3:
            wynik += 1

    print(wynik)


##dzielniki(2,6)
dzielniki(80000,90000)
##dzielniki(2,1_000_000)



##def dzielniki(a,b):
##    liczba_dz = [2] * 1_000_001
##    liczba_dz[0] = 0
##    liczba_dz[1] = 1
##    wynik = 0
##
##    for i in range(2,1_000_000 + 1):
##        if liczba_dz[i] == 2:
##            for j in range(i * 2, 1_000_000,i):
##                liczba_dz[j] += 1
##
##    for i in range(a, b + 1):
##        if liczba_dz[i] == 3:
##            wynik += 1
##
##    print(wynik)


























