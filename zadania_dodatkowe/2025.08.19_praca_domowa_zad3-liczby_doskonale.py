from math import *

def wszystkie_dzielniki(liczba):
    dzielniki = []
    liczba_dzielnikow = 0
    for i in range(2,liczba // 2 + 1):
        if liczba % i == 0:
            dzielniki.append(i)
            liczba_dzielnikow += 1

    iloczyn = 1
    idx = 0
    while iloczyn <= liczba and idx < liczba_dzielnikow:
        iloczyn *= dzielniki[idx]
        idx += 1

    if iloczyn == liczba:
        return True
    return False

def doskonale():
    n = int(input())
    przedzialy = []
    najw = 0

    for i in range(n):
        pierwsza,druga = list(map(int,input().split()))
        przedzialy.append([pierwsza,druga])
        najw = max(najw,pierwsza,druga)
        
    wyniki = [0] * n
    lista = [i for i in range(2,najw + 1)]

    for i in range(n):
        przedzial = przedzialy[i]
        pocz = przedzial[0]
        kon = przedzial[1]
        for liczba in range(pocz, kon + 1):
            if wszystkie_dzielniki(liczba):
                wyniki[i] += 1

    for i in range(n):
        print(str(wyniki[i]))


doskonale()




























