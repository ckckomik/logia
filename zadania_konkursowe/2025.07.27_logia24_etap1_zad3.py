from math import *

def spirala():
    wejscie = int(input())
    dlugosc = wejscie
    wynik = 0
    ile = 1
    
    for i in range(dlugosc):
        wynik += dlugosc
        if i >= 1:
            dlugosc -= 1
    
    for i in range(wejscie):
        if i  > 1:
            ile += 1

        wynik += ile

    wynik += 2
    return wynik


print(spirala())











