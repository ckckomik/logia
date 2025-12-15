from math import *

def ile(kwota):
    wynik = 0
    ile_zost = kwota
    suma = 0

    while ile_zost != 0:
        suma = 0
        liczba = 1
        while liczba <= ile_zost:
            liczba *= 3
            
        liczba = int(liczba/3)
        suma += liczba
        wynik += 1
        ile_zost -= suma
        
    return wynik

print(ile(1))
print(ile(3))
print(ile(29))
print(ile(64))
print(ile(1_000_000))


    





























