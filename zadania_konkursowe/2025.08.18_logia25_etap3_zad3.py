from math import *

def kolejka():
    n = int(input())
    dl = 10 ** 5
    lista = list(map(int,input().split()))
    dl_listy = len(lista)
    wynik = [0,0]

    for i in range(dl_listy):
        liczba = 0
        dl_temp = 0
        uczen = lista[i]
        for j in range(i, dl_listy):
            if liczba == n:
                break
            if lista[j] == uczen:
                liczba += 1
            dl_temp += 1
        if dl_temp < dl and dl_temp != 0 and liczba == n:
            dl = dl_temp
            idx = i + 1
            wynik[0] = idx
            wynik[1] = dl
        
    return wynik 


print(*kolejka())


































