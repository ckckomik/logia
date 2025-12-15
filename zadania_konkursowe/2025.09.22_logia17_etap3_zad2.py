from math import *

def abc(koraliki):
    liczba_n = 0
    liczba_c = 0
    liczba_z = 0

    for i in koraliki:
        if i not in "ncz":
            liczba_n += 1
            liczba_c += 1
            liczba_z += 1
        if i == "n":
            liczba_n += 1
        if i == "c":
            liczba_c = max(liczba_n,liczba_c) + 1
        if i == "z":
            liczba_z = max(liczba_n,liczba_c,liczba_z) + 1

    print(len(koraliki) - max(liczba_n,liczba_c,liczba_z))




abc("nncnnbffbbbccczzzcz")
abc('zzzznnnnz')

















    
