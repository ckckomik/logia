from math import *

def KOSTKA(gra):
    najw = 0
    najdl = []
    n = len(gra)

    for i in range(n):
        kandydat = len(gra[i][1])
        if kandydat > najw:
            najw = kandydat
            najdl = []
            najdl.append(gra[i])
        elif kandydat == najw:
            najdl.append(gra[i])

    liczba_najdl = len(najdl)
    liczba = 0
    idx = 0
    licznik = 0
    
    while licznik < liczba_najdl:
        if najdl[idx][1][-1] == "6":
            liczba += 1
            idx += 1
            ktory = idx
        else:
            najdl.pop(idx)
        licznik += 1

    if liczba == 1:
        return najdl[ktory][0]

    maxi = 0

    for i in range(len(najdl)):
        zlicz = 0
        najdl[i][1] = list(map(int,najdl[i][1]))
        suma = sum(najdl[i][1])
        if suma > maxi:
            maxi = suma
            osoba = najdl[i][0]
            
    return osoba


print(KOSTKA([["Danka","555"],["Andrzej","236116"],["Marek","326336616"],
       ["Adam", "416516636"],["Karol","416126"] ,["Grzesio","1461564"],
       ["Krzysio","342"]]))

print(KOSTKA([["Monia","56"],["Kari","36"],["Basia","46"],["Zosia","46"]]))


6











