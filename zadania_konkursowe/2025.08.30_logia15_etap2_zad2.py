from math import *

def redukcja(liczba):
    lista = list(str(liczba))
    pierwsze_wejscie = True
    zmiany = 0
    wynik = 0
    idx = -2

    if len(lista) == 1:
        print(0)
        pierwsze_wejscie = False
    
    while zmiany > 0 or pierwsze_wejscie:
        zmiany = 0
        pierwsze_wejscie = False
        if len(lista) == 1:
            break
        print(lista,idx,idx + 1)
        if lista[idx] == lista[idx + 1]:
            zmiany += 1
            suma = int(lista[idx]) + int(lista[idx + 1])
            lista.pop(idx)
            lista[idx] = str(suma)[-1]
##            print(lista,idx)
        else:
            idx -= 1
            
    print(*lista,sep = "")




redukcja(84211)
redukcja(426633)	










##pierwsze_wejscie = False
##        for i in range(-2,-len(lista),-1):
####            print(lista[i],lista[i - 1])
##            if lista[i] == lista[i + 1]:
##                print(":)")
##                suma = int(lista[i]) * 2
##                print(lista[i])
##                lista.pop(i)
##                print(lista[i + 1])
##                lista.pop(i + 1)
##                lista.insert(i,suma % 10)
##                zmiany += 1
















