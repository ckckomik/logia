from math import *

def LLPP(pocz,kon):
    wynik = 0
    statusy = [0 for i in range(10_002)]
    pierwsze = []

    for i in range(2,10_001):
        if statusy[i] == 0:
            for j in range(i * 2,10_001,i):
                statusy[j] = 1

    for i in range(10_001):
        if statusy[i] == 0:
            pierwsze.append(i)

    for i in range(3,len(pierwsze) - 1):
        suma = pierwsze[i] + pierwsze[i + 1]
        srednia = suma / 2
        if srednia < pocz:
            continue
        if srednia > kon:
            break
        wynik += 1

    print(wynik)
    

LLPP(5,7)
LLPP(7,16)
print()
LLPP(1,3) #moje
LLPP(2,4)
LLPP(3,10_000)
LLPP(4,25)
LLPP(2012,2025)
