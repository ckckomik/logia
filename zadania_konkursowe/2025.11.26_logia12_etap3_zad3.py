from math import *

def kombinowanie(kombinacja,miasta):
    if len(miasta) == 0:
        return [kombinacja]
    lista = []
    for i in range(len(miasta)):
        k = kombinowanie(kombinacja + miasta[i],miasta[0:i] + miasta[i+1:len(miasta)])
        for kombo in k:
            lista.append(kombo)
    return lista

def zliczanie(kombo,zmiany,ulozenie):
    if ulozenie == kombo:
        return zmiany
    skrajny_prawo = kombo[-1]
    skrajny_lewo = kombo[0]
    idxp = ulozenie.index(skrajny_prawo)
    zmiana_prawy = len(kombo)-1 - idxp
    zmiany += zmiana_prawy
    ulozenie.pop(idxp)
    ulozenie.append(skrajny_prawo)
    idxl = ulozenie.index(skrajny_lewo)
    zmiana_lewy = idxl
    zmiany += zmiana_lewy
    ulozenie.pop(idxl)
    ulozenie.insert(0,skrajny_lewo)
    return zliczanie(kombo[1:len(kombo)-1],zmiany,ulozenie[1:len(ulozenie)-1])

def Miasta(A,T,Z):
    miasta = list(A)
    kombinacje = kombinowanie("",miasta)
    min_zmiany = 10 ** 6
    wynik = ""
    for kombo in kombinacje:
        licznikA = zliczanie(list(kombo),0,list(A))
        licznikT = zliczanie(list(kombo),0,list(T))
        licznikZ = zliczanie(list(kombo),0,list(Z))
        suma = licznikA + licznikT + licznikZ
        if suma < min_zmiany:
            min_zmiany = suma
            wynik = kombo
    return wynik


print(Miasta("PŁKW","WPŁK","PWKŁ"))
print(Miasta("TSG","TGS","GST"))
print("Własne:")
print(Miasta("MO","MO","OM"))
print(Miasta("WLK","KLW","LWK"))





























