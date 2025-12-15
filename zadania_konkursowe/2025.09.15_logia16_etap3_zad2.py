from math import *

def liczby(lista):
    n = len(lista)
    dzielniki = [[1,lista[i]]for i in range(n)]
    wynik = []

    for i in range(n):
        liczba = lista[i]
        skonczyl = False
        for a in range(1,liczba // 2 + 2):
            if skonczyl:
                break
            for b in range(a,liczba + 1):
                if a > b:
                    skonczyl = True
                    break
                if a * b == liczba:
                    if abs(a - b) < abs(dzielniki[i][0] - dzielniki[i][1]):
                        dzielniki[i] = [a,b]
    print(dzielniki)

    
liczby([13,44,42])
liczby([12,7,10,24])
liczby([4,25,46,33])
