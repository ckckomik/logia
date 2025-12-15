from math import *

def skret(n,zolte_pola):
    kolumny = [[] for i in range(n)]
    nowe_pola = []
    wiersze = [[]for i in range(n)]
    po_zmianie = []

    for i in range(n):
        for j in range(i * n,i * n + n):
            if (j + 1) in zolte_pola:
                wiersze[i].append("x")
            else:
                wiersze[i].append(" ")

    for i in range(n):
        kolumny[-1 - i] = wiersze[i]

    for i in range(n):
        for j in range(n):
            po_zmianie.append(kolumny[j][i])

    for i in range(n * n):
        if po_zmianie[i] == "x":
            nowe_pola.append(i + 1)

    return nowe_pola

def szyfr():
##    n = 6
##    zolte_pola = [1,4,8,12,15,20,23,30,34]
##    napis = "cxrizboeaxwkdwaaajwwgnasikzlezoy.afa"
##    n = 4
##    zolte_pola = [1,2,11,12]
##    napis = "alaaaiakloamatpsmaztsajaoikovp.f"
    n = 2
    zolte_pola = [1]
    napis = "abdcefhgijlk"
    liczba_zoltych = len(zolte_pola)
    temp = ""
    wynik = ""

    for i in range(4):
        for j in range(liczba_zoltych):
            temp += str(napis[zolte_pola[j] - 1])
        zolte_pola = skret(n,zolte_pola)

    print(temp)
    idx = 0
    while idx < len(temp) and temp[idx] != ".":
        wynik += temp[idx]
        idx += 1
    return wynik




print(szyfr())



























