from math import *

def ILEOD(liczba):
    odjemnik = 0
    nie_binarna = int(liczba,2)
    while "11" in bin(nie_binarna - odjemnik)[2:] or "00" in bin(nie_binarna - odjemnik)[2:]:
        odjemnik += 1
    return bin(odjemnik)[2:]
                         

print(ILEOD("101"))
print(ILEOD("111"))
print(ILEOD("1101"))























