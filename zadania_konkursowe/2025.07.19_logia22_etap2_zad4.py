from math import *


def szyfr_kolumnowy():
    wiadomosc,klucz = input().split()
    posort_klucz = sorted(klucz)
    temp = [0] * len(klucz)
    kolumny = [''] * len(klucz)
    kolejnosc_wypisania = []
    idx = 0

    #teraz dowiemy sie kolejnosci wypisania kolumn jakby
    for i in range(len(klucz)):
        temp[i] = [posort_klucz[i],i+1]

    for i in range(len(klucz)):
        for j in range(len(temp)):
            if klucz[i] == temp[j][0]:
                kolejnosc_wypisania.append(temp[j][1])
                temp.pop(j)
                break

    for a in range(len(wiadomosc)):
        if idx == len(klucz):
            idx = 0
            
        kolumny[idx] += (wiadomosc[a])
        idx += 1

    for i in range(len(klucz)):
        print(kolumny[kolejnosc_wypisania[i]-1],end='')
    

szyfr_kolumnowy()



































