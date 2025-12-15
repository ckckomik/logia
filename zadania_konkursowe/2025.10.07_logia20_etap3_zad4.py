import copy

def koduj(napis,ile):
    dl_wier = 1
    wiersze = []
    
    while dl_wier ** 2 < len(napis):
        dl_wier += 1
        
    for i in range(0,dl_wier**2,dl_wier):
        fragment = list(napis[i:i+dl_wier])
        wiersze.append(fragment)
        if len(fragment) < dl_wier:
            for j in range(dl_wier - len(fragment)):
                wiersze[-1].append(" ")
        
    wier_wyniku = copy.deepcopy(wiersze) #bo przy niep. na srodku

    dl_napisu = len(napis)
    liczba = dl_wier
    warstwy = [[]for i in range(dl_wier//2)]

    for i in range(dl_wier//2):
        warstwy[i].extend(wiersze[i][i:liczba-1])
        for w in range(i,liczba):
            warstwy[i].append(wiersze[w][liczba-1])
        warstwy[i].extend(wiersze[liczba-1][liczba-2:i:-1]) #??
        for w in range(liczba-1,i,-1):
            warstwy[i].append(wiersze[w][dl_wier-liczba])
        liczba -= 1
        
    for i in range(dl_wier//2):
        for j in range(ile): #mod ustawic!
            el_przemieszczajacy = warstwy[i][-1]
            warstwy[i].insert(0,el_przemieszczajacy)
            warstwy[i].pop(-1)
        
    liczba = dl_wier
    temp = 1
    
    for i in range(dl_wier//2):
        wier_wyniku[i][i:liczba-1] = warstwy[i][0:liczba-1-i]
        teraz_idx = liczba - 1 - i
        for w in range(i,liczba-1):
            wier_wyniku[w][liczba-1] = warstwy[i][teraz_idx]
            teraz_idx += 1
        for kol in range(liczba-1,i,-1):
            wier_wyniku[liczba-1][kol] = warstwy[i][teraz_idx]
            teraz_idx += 1
        for w in range(liczba-1,i,-1): 
            wier_wyniku[w][i] = warstwy[i][teraz_idx]
            teraz_idx += 1

        liczba -= 1
        temp += 2


    wynik = ""
    for i in range(len(wier_wyniku)):
        for j in range(dl_wier):
            if wier_wyniku[i][j] != " ":
                wynik += wier_wyniku[i][j]

    print(wynik)



##koduj("tajnawiadomoscantka",1)
##koduj("tajniak",8)
koduj("spotkanieodrugiejgodzinienaparkingu",2)









































