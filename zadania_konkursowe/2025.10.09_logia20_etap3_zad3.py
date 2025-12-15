from math import *
import copy

def koduj(napis,ile):
    dl_wier = 1
    wiersze = []
    dl = len(napis)
    
    while dl_wier ** 2 < dl:
        dl_wier += 1
        
    while dl < dl_wier ** 2:
        napis += " "
        dl += 1

    for w in range(0,dl_wier ** 2,dl_wier):
        wiersze.append(list(napis[w:w+dl_wier]))

    wynik_wiersze = copy.deepcopy(wiersze)
    warstwy = [[]for i in range(dl_wier // 2)]
    do = dl_wier

    for od in range(dl_wier // 2):
        for kol in range(od,do-1):
            warstwy[od].append(wiersze[od][kol])
        for wier in range(od,do):
            warstwy[od].append(wiersze[wier][do-1])
        for kol in range(do-2,od,-1):
            warstwy[od].append(wiersze[do-1][kol])
        for wier in range(do-1,od,-1):
            warstwy[od].append(wiersze[wier][od])
        do -= 1

    for i in range(dl_wier // 2):
        for j in range(ile):
            element = warstwy[i][-1]
            warstwy[i].insert(0,element)
            warstwy[i].pop(-1)

    do = dl_wier
    
    for od in range(dl_wier // 2):
        idx_w_warstwie = 0
        for kol in range(od,do-1):
            wynik_wiersze[od][kol] = warstwy[od][idx_w_warstwie]
            idx_w_warstwie += 1
        for wier in range(od,do-1):
            wynik_wiersze[wier][do-1] = warstwy[od][idx_w_warstwie]
            idx_w_warstwie += 1
        for kol in range(do-1,od,-1):
            wynik_wiersze[do-1][kol] = warstwy[od][idx_w_warstwie]
            idx_w_warstwie += 1
        for wier in range(do-1,od,-1):
            wynik_wiersze[wier][od] = warstwy[od][idx_w_warstwie]
            idx_w_warstwie += 1
        do -= 1

    wynik = ""
    for w in range(len(wynik_wiersze)):
        wiersz = wynik_wiersze[w]
        for e in wiersz:
            if e != " ":
                wynik += e
    print(wynik)
    


koduj("tajnawiadomoscantka",1)
koduj("tajniak",8)
koduj("spotkanieodrugiejgodzinienaparkingu",2) 




































