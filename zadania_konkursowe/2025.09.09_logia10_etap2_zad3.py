from math import *

def ROBOT(trasa):
    wynik = 0
    dl = 1005
    wiersze = [[0 for i in range(dl)] for j in range(dl)]
    poz = [500,250] #wier, kol
    wiersze[poz[0]][poz[1]] += 1

    for i in range(len(trasa)):
        if trasa[i] == "N":
            poz[0] += 1
        elif trasa[i] == "E":
            poz[1] += 1
        elif trasa[i] == "S":
            poz[0] -= 1
        else:
            poz[1] -= 1
        wiersze[poz[0]][poz[1]] += 1

    for i in range(dl):
        for j in range(dl):
            if wiersze[i][j] > 1:
                wynik += 1
    print(wynik)


ROBOT("NESW")
ROBOT("NNESWWSEE")
##print("koniec")












