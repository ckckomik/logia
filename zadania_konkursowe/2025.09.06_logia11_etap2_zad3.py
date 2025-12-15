from math import *

def PIONEK(w,p,c):
    pola = p
    dl_w = len(pola) // w
    wiersze = []
    gdzie_sa = []
    roznice = []
    idx = 0

    for i in range(w):
        wiersze.append(list(pola[idx : idx + dl_w]))
        idx += dl_w

    for w in range(w):
        for i in range(dl_w):
            if str(c) in wiersze[w][i]:
                gdzie_sa.append([w,i])

    liczba = len(gdzie_sa)
    
    for i in range(liczba):
        for j in range(i + 1,liczba):
            roznica_el = abs(gdzie_sa[i][1] - gdzie_sa[j][1])
            roznica_wier = abs(gdzie_sa[i][0] - gdzie_sa[j][0])
            suma_roznic = roznica_el + roznica_wier
            roznice.append(suma_roznic)

    print(min(roznice))
    


PIONEK(1,"444474744474",7)
PIONEK (2,"444474744474",7)
PIONEK (3,"532378832375",5)

print()
PIONEK(2,"2552",5) #moje
PIONEK(1,"11",1)










