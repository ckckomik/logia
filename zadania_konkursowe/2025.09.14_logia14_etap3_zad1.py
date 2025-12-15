from math import *
from collections import *

def glowa_r(lista):
    rodzice = []
    dzieci = []
    dl = len(lista)
    for i in range(dl):
        rodzice.append(lista[i][0])
        dzieci.append(lista[i][1])

    for i in range(dl):
        if lista[i][0] not in dzieci:
            return lista[i][0]

def usuwanie(wynik_od_i):
    wynik_od_i = "".join(map(str,wynik_od_i))
    licznik_otwierajacych = 0
    for i in wynik_od_i:
        if i == "[":
            licznik_otwierajacych += 1

    if licznik_otwierajacych == 1:
        return "podwojne"
    
    return "zwykle"


def pokolenia(lista):
    wynik = []
    wynik.append(glowa_r(lista))
    slownik = defaultdict(list)
    n = len(lista)

    for i in range(n):
        slownik[lista[i][0]].append(lista[i][1])

    if n == 1:
        for i in range(1,n * 2 + 1):
            wynik.pop(1)
        return wynik
    
    wynik.append(slownik[glowa_r(lista)])
    for i in range(n * 2 + 2) :
        wynik.append([])

    skonczyl = False
    pokolenie = 1

    while skonczyl == False:
        skonczyl = True
        for i in range(len(wynik[pokolenie])):
            if "".join(map(str,wynik[pokolenie][i])) in slownik:
                skonczyl = False
                wynik[pokolenie + 1].append(slownik.get("".join(map(str,wynik[pokolenie][i]))))
        if skonczyl == False:
            pokolenie += 1

    for i in range(len(wynik) - pokolenie - 1):
        wynik.pop(pokolenie + 1)

    for i in range(len(wynik)):
        if usuwanie(wynik[i]) == "podwojne":
            wynik[i] = "".join(map(str,wynik[i]))
            wynik[i] = list(wynik[i])
            wynik[i].pop(0)
            wynik[i].pop(-1)
            wynik[i].pop(0)
            wynik[i].pop(-1)
            wynik[i] = "".join(map(str,wynik[i]))
            temp = []
            temp.append(wynik[i])
            wynik[i] = temp

    print(wynik)




pokolenia([["a", "b"], ["b", "x"], ["a", "d"], ["a", "z"]])	

pokolenia([["Ula", "Ala"], ["Ola", "Ula"], ["Ela", "Ola"],
["Ela", "Jan"]])




##[pokolenie][i]































