from math import *

def nowe_zolte(n,wiersze,zolte):
    nowe = [[0 for i in range(n)]for i in range(n)]
    stri = "".join(map(str,wiersze))
    zwracamy = nowe.copy()
    
    for i in range(n**2):
        if i+1 in zolte:
            nowe[i//n][i%n] = 1

##    print(nowe)
        
    for kol in range(-1,-n-1,-1):
        for wier in range(n):
            zwracamy[wier][kol] = nowe[wier][kol]

    print(zwracamy)



def odszyfruj():
    wynik = ""
    n = 6
    zolte = [1,4,8,12,15,20,23,30,34]
    szyfr = "cxrizboeaxwkdwaaajwwgnasikzlezoy.afa"
    wiersze = []

    for i in range(0,n**2,n):
        wiersz = szyfr[i:i+n]
        wiersze.append(wiersz)

    print(wiersze)
    
    for i in range(4):
        wiersze = "".join(map(str,wiersze))
        for j in range(len(zolte)):
            wynik += wiersze[zolte[j] - 1]
            
        szyfr = wiersze
        wiersze = []
        
        for m in range(0,n**2,n):
            wiersz = szyfr[m:m+n]
            wiersze.append(wiersz)
        
        print(szyfr,wiersze)
        wiersze = nowe_zolte(n,wiersze,zolte)
            
        break

    print(wynik)
    




odszyfruj()
















