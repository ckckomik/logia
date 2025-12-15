from math import *
import copy

def kombinowanie(miasta,kombo):
    if len(miasta) == 0:
        return [kombo]
    lista = []
    for m in miasta:
        idx = miasta.index(m)
        kombinacje = kombinowanie(miasta[0:idx] + miasta[idx+1:len(miasta)],kombo + m)
        for k in kombinacje:
            lista.append(k)
    return lista

def zliczanie(kombo,uklad):
    zmiany = 0
    pozycja = {miasto:i for i,miasto in enumerate(uklad)}
    dl = len(kombo)
    for i in range(dl):
        for j in range(i+1,dl):
            if pozycja[kombo[i]] > pozycja[kombo[j]]:
                zmiany += 1
    return zmiany

def Miasta(A,T,Z):
    min_zmiany = 10 ** 6
    wynik = ""
    miasta = list(A)
    kombinacje = kombinowanie(miasta,"")
    for kombo in kombinacje:
        licznika = zliczanie(list(kombo),A)
        licznikt = zliczanie(list(kombo),T)
        licznikz = zliczanie(list(kombo),Z)
        kandydat = licznika + licznikt + licznikz
        if kandydat < min_zmiany:
            min_zmiany = kandydat
            wynik = kombo
    return wynik


print(Miasta("PŁKW","WPŁK","PWKŁ"))
print(Miasta("TSG","TGS","GST"))
print("Własne:")
print(Miasta("ABCD","DCAB","DACB"))
print(Miasta("AB","BA","BA"))
print(Miasta("MONIKA","ONIKAM","KANIMO"))
print(Miasta("ABC","CAB","BCA"))





























