from math import *

def deszyfr(alfabet,lista):
    wynik = [""]
    lista = sorted(lista,key=lambda x:x[1])
    idx = 0

    for i in range(len(lista)):
        if lista[i][0] == 0:
            wynik.append("")
            idx += 1
            continue
        literka = alfabet[lista[i][0] // 10 - 1]
        wynik[idx] += literka
    
    print(wynik)


deszyfr("acdeh",[[10,20],[30,10],[50,40],[20,30]])
deszyfr('rklotam',[[60,10],[30,20],[60,30],[0,40],[70,50],
                   [60,60],[0,70],[20,80],[40,90],[50,100],[60,110]])

print()
deszyfr("akinoM",[[60,10],[50,20],[40,30],[30,40],[20,50],[10,60]]) #moje





















