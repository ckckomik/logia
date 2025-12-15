from math import *

def kasowanie_pustych(listyliczb):
    idx = 0
    while idx < len(listyliczb):
        if listyliczb[idx] == []:
            listyliczb.pop(idx)
        else:
            idx += 1
    return listyliczb

def SCALAJ(listyliczb):
    wynik = []
    maxi = 0
    for i in listyliczb:
        maxi = max(maxi,max(i))
    dl = 0
    for i in listyliczb:
        dl += len(i)
    while len(wynik) < dl:
        najm = maxi + 1
        kandydaci = []
        idxy = []
        for a in range(len(listyliczb)):
            lista = listyliczb[a]
            if len(lista) == 0:
                continue
            if lista[0] < najm:
                kandydaci = [lista[0]]
                idxy = [a]
            elif lista[0] == najm:
                kandydaci.append(lista[0])
                idxy.append(a)
        for i in range(len(kandydaci)):
            wynik.append(kandydaci[0])
        for idx in idxy[::-1]:
            listyliczb[idx].pop(0)
    print(sorted(wynik))

SCALAJ([[2,4,6,8,10],[1,3,5],[1,2,3]])
SCALAJ([[3,4,5],[1,2],[6]])

































