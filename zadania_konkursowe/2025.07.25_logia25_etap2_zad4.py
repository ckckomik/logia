from math import *

def palindrom():
    napis = input()
    wynik = []
    wystapienia = [0] *26
    czy_wyst_niep = False
    lista_par = [0] *26
    bylo = [False] *26
    
    for i in range(len(napis)):
        wystapienia[ord(napis[i]) - 97] += 1

    for i in range(26):
        if wystapienia[i] %2 != 0:
            wystapienia[i] -= 1
            wynik.append(chr(97 + i))
            break

    for i in range(26):
        lista_par[i] += wystapienia[i]//2

    for i in range(25,-1,-1):
        for j in range(lista_par[i]):
            wynik.append(chr(97+i))
            wynik.insert(0,chr(97+i))

    return wynik


print(*palindrom(),sep='')




























