from math import *

def kolumnowanie(wiersze,k):
    ile = len(wiersze)
    kol = []
    for i in range(k,ile):
        if len(wiersze[i]) <= k:
            continue
        kol.append(wiersze[i][k])     
    return kol

def kolit(slowo):
    wynik = 0
    ile = 1
    idx = 0
    dl = len(slowo)
    wiersze = []
    
    while idx < dl:
        if idx + ile < dl:
            wiersze.append(slowo[idx:idx+ile])
        else:
            wiersze.append(slowo[idx:dl])
        idx += ile
        ile += 1

    kolumny = []
    dl = len(wiersze)

    for k in range(dl):
        kolumna = kolumnowanie(wiersze,k)
        if len(kolumna) > 0:
            kolumny.append(kolumna)

    for k in kolumny:
        if k.count(k[0]) == len(k): 
            wynik += 1
    print(wynik)
    

kolit("ABCDEFGH")
kolit("ALAMAKRABY")
kolit("")



































