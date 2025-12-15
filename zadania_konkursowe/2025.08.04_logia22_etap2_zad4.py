from math import *

def szyfr_kolumnowy():
    wiadomosc,klucz = input().split()
    lista = []
    temp = [""] * len(klucz)
    wynik = []
    kolejnosc = []

    for i in range(len(klucz)):
        lista.append([i,klucz[i]])

    lista = sorted(lista,key= lambda m: m[1])
    for i in range(len(klucz)):
        lista[i].append(i)
        
    lista = sorted(lista,key= lambda M: M[0])
    for m in range(len(klucz)):
        kolejnosc.append(lista[m][2])

    ktora = 0
    for i in range(len(wiadomosc)):
        temp[ktora] += wiadomosc[i]
        ktora += 1
        if ktora == len(klucz):
            ktora = 0

    for i in range(len(klucz)):
        wynik.append(temp[kolejnosc[i]])
    
    return wynik



print(*szyfr_kolumnowy(),sep="")






































