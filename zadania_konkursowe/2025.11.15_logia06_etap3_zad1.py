from math import *

def trojkatne():
    lista = []
    podstawa = 2
    suma = 1
    while suma <= 220:
        lista.append(suma)
        suma += podstawa
        podstawa += 1
    return lista

def NATR(ll):
    tr = trojkatne()
    dl = len(tr)
    wynik = []
    for liczba in ll:
        udalo_sie = False
        for a in range(dl):
            for b in range(a,dl):
                if tr[a] + tr[b] == liczba:
                    udalo_sie = True
                    wynik.append([tr[a],tr[b]])
                    break
            if udalo_sie:
                break
        if udalo_sie == False:
            wynik.append([])
    return wynik


print(NATR([94,2,3,4,5,30,81]))
