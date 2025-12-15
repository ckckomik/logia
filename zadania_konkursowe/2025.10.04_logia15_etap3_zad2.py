from math import *

def lewo(n,wiersz):
    for idx in range(-1,-n,-1):
        while wiersz[idx] == wiersz[idx-1] and wiersz[idx] != 0 and wiersz[idx-1] != 0:
            suma = str(wiersz[idx] + wiersz[idx-1])
            wiersz[idx-1] = int(suma[-1])
            wiersz.append(0)
            wiersz.pop(idx-1) # idx-1 bo DODALISMY 0 OD KONCA!
        while wiersz[idx] != 0 and wiersz[idx-1] == 0:
            wiersz[idx-1] = wiersz[idx]
            wiersz.pop(idx)
            wiersz.append(0)
    return wiersz

def prawo(n,wiersz):
    for idx in range(n-1):
        while wiersz[idx] == wiersz[idx+1] and wiersz[idx] != 0 and wiersz[idx+1] != 0:
            suma = str(wiersz[idx] + wiersz[idx+1])
            wiersz[idx+1] = int(suma[-1])
            wiersz.insert(0,0)
            wiersz.pop(idx+1)
        while wiersz[idx] != 0 and wiersz[idx+1] == 0:
            wiersz[idx+1] = wiersz[idx]
            wiersz.pop(idx)
            wiersz.insert(0,0)
    return wiersz

def kolumnowanie(n,wiersze,k):
    kol = []
    for i in range(n):
        kol.append(wiersze[i][k])
    return kol

def redukcja(wiersze,kierunki):
    n = len(wiersze)

    for i in range(len(kierunki)):
        if kierunki[i] == "l":
            for w in range(n):
                wiersze[w] = lewo(n,wiersze[w])
        
        if kierunki[i] == "p":
            for w in range(n):
                wiersze[w] = prawo(n,wiersze[w])
            
        if kierunki[i] == "d":
            for k in range(n):
                kolumna = kolumnowanie(n,wiersze,k)
                kolumna = prawo(n,kolumna)
                for w in range(n):
                    wiersze[w][k] = kolumna[w]
                
        if kierunki[i] == "g":
            for k in range(n):
                kolumna = kolumnowanie(n,wiersze,k)
                kolumna = lewo(n,kolumna)
                for w in range(n):
                    wiersze[w][k] = kolumna[w]
            
    print(wiersze)



redukcja([[0,2,4],[4,4,8],[4,0,8]],'dldld')
redukcja([[1,1,1,1],[1,1,1,1],[1,1,1,1],[1,1,1,1]],'lpdg')
redukcja([[1,1],[1,1]],"lg")




























