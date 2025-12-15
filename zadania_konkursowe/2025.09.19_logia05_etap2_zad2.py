from math import *

def POWIEL(slowo,liczba):
    wynik = ""
    stri = str(liczba)
    n = len(slowo)
    dl = len(stri)

    for i in range(n):
        ile = int(stri[i%dl])
        wynik += slowo[i] * ile

    return wynik


print(POWIEL("krokodyl",123))
print(POWIEL("lis",2005))

























    
