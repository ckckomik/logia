from math import *

def kolumnowanie(n,wiersze):
    kolumny = [[0 for i in range(n)]for i in range(n)]
    for k in range(n):
        for w in range(n):
            kolumny[k][w] = wiersze[w][k]
    return kolumny

def zmiana_zoltych(n,zolte_pola):
    wiersze = [[0 for i in range(n)]for i in range(n)]
    for w in range(n):
        for p in range(n):
            if w * n + p + 1 in zolte_pola:
                wiersze[w][p] = 1
    pola = []
    wiersze = kolumnowanie(n,wiersze[::-1])
    for w in range(n):
        wiersze[w] = wiersze[w]
    for w in range(n):
        for e in range(n):
            if wiersze[w][e] == 1:
                pola.append(w * n + 1 + e)
    return pola

def szyfr():
    n = int(input())
    zolte_pola = list(map(int,input().split()))
    plansza = input()
    wiersze = []
    napis = ""

    for i in range(0,n*n,n):
        wiersze.append(plansza[i : i + n])
        for i in range(4):
            for j in range(len(zolte_pola)):
                napis += plansza[zolte_pola[j] - 1]
            zolte_pola = zmiana_zoltych(n,zolte_pola)

    wynik = ""
    print(napis)
    for i in range(len(napis)):
        if napis[i] == ".":
            break
        wynik += napis[i]
        
    print(wynik)
    

szyfr()






























