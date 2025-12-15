from math import *

def rekurencja(mozliwosci,uklad):
    if len(mozliwosci) == 0:
        return [uklad]
    uklady = []
    for m in mozliwosci[0]:
        wynik = rekurencja(mozliwosci[1:],uklad + m)
        for u in wynik:
            uklady.append(u)
    return uklady

def DESZYFR(zaszyfr,klucz1,klucz2):
    mozliwosci = []
    samogl = "aeiouy"
    alf = "abcdefghijklmnopqrstuvwxyz" * 5
    for i in zaszyfr:
        lista = []
        skladnik = 26 - klucz1
        if alf[ord(i) - 97 + skladnik] in samogl:
            lista.append(alf[ord(i) - 97 + skladnik])
        skladnik = 26 - klucz2
        if alf[ord(i) - 97 + skladnik] not in samogl:
            lista.append(alf[ord(i) - 97 + skladnik])
        mozliwosci.append(lista)
    return rekurencja(mozliwosci,"")


print(DESZYFR("fycmqva",2,2))
print(DESZYFR("epi",4,3))




