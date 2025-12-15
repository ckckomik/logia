from math import *

def kolumnowanie(wiersze,idx_k):
    kolumna = []
    for w in wiersze:
        kolumna.append(w[idx_k])
    return kolumna

def wierszowanie(n,wiersze,kolumna,idx_k):
    for i in range(n):
        wiersze[i][idx_k] = kolumna[i]
    return wiersze

def lewo(n,wiersz):
    zmiana = True
    while zmiana:
        zmiana = False
        for i in range(-1,-1-n + 1,-1):
            if wiersz[i] == wiersz[i-1] and wiersz[i] != 0:
                suma = int(str(wiersz[i] + wiersz[i-1])[-1])
                wiersz[i-1] = suma
                wiersz[i] = 0
                zmiana = True
            if wiersz[i] != 0 and wiersz[i-1] == 0:
                element = wiersz[i]
                wiersz[i-1] = element
                wiersz[i] = 0
                zmiana = True
    return wiersz

def prawo(n,wiersz):
    zmiana = True
    while zmiana:
        zmiana = False
        for i in range(0,n-1):
            if wiersz[i] == wiersz[i+1] and wiersz[i] != 0:
                suma = int(str(wiersz[i] + wiersz[i+1])[-1])
                wiersz[i+1] = suma
                wiersz[i] = 0
                zmiana = True
            if wiersz[i] != 0 and wiersz[i+1] == 0:
                element = wiersz[i]
                wiersz[i+1] = element
                wiersz[i] = 0
                zmiana = True
    return wiersz

def redukcja(wiersze,pochylenia):
    n = len(wiersze)
    liczba = len(pochylenia)

    for i in range(liczba):
        if pochylenia[i] == "p":
            for i in range(n):
                wiersze[i] = prawo(n,wiersze[i])
        if pochylenia[i] == "l":
            for i in range(n):
                wiersze[i] = lewo(n,wiersze[i])
        if pochylenia[i] == "g":
            for i in range(n):
                kolumna = kolumnowanie(wiersze,i)
                kolumna = lewo(n,kolumna)
                wiersze = wierszowanie(n,wiersze,kolumna,i)
        if pochylenia[i] == "d":
            for i in range(n):
                kolumna = kolumnowanie(wiersze,i)
                kolumna = prawo(n,kolumna)
                wiersze = wierszowanie(n,wiersze,kolumna,i)    
    print(wiersze)


redukcja([[0,2,4],[4,4,8],[4,0,8]],"dldld")
redukcja([[1,1,1,1],[1,1,1,1],[1,1,1,1],[1,1,1,1]],"lpdg")	




































