from math import *

def nowe_pola(n,pola):
    teraz = ""
    for i in range(n**2):
        if i + 1 in pola:
            teraz += "1"
        else:
            teraz += "0"
    nowe = ""
    for k in range(n-1,-1,-1):
        for w in range(0,n**2,n):
            nowe += teraz[k + w]
    nowe = nowe[::-1]
    npola = []
    for i in range(len(nowe)):
        if nowe[i] == "1":
            npola.append(i + 1)    
    return npola

def szyfr():
    n = int(input())
    pola = list(map(int,input().split()))
    napis = input()
    s = sqrt(len(napis))
    wynik = ""

    for i in range(0,len(napis),n**2):
        ciag = napis[i:i + n**2]
        for obrot in range(4):
            for p in pola:
                wynik += ciag[p-1]
            pola = nowe_pola(n,pola)

    if "." in wynik:
        wynik = wynik[0:wynik.index(".")]
        wynik = "".join(map(str,wynik))
    print(wynik)
        





szyfr()













