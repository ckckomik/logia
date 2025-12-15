from math import *

def ILEPD(m,n):
    dzielniki = [[]for i in range(10_002)]
    wynik = 0

    for i in range(1,10_002):
        for j in range(i * 2,10_002,i):
            dzielniki[j].append(i)
    
    for i in range(m,n):
        if i < 2:
            continue
        if i % sum(dzielniki[i]) == 0:
            wynik += 1

    return wynik
    

##print(ILEPD(10,100))
print(ILEPD(1,10_000))



















