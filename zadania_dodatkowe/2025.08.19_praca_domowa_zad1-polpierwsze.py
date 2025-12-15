from math import *

def polpierwsze():
    zapytania = int(input())
    przedzialy = []
    najw = 0
    for i in range(zapytania):
        pierwsza,druga = list(map(int,input().split()))
        najw = max(najw,pierwsza,druga)
        przedzialy.append([pierwsza,druga])
    
    wyniki = []
    prefiks = [0] * (najw + 1)
    najm_dzielnik = [0] * (najw + 1)
    i = 2

    while i * i <= najw:
        if najm_dzielnik[i] == 0:
            for j in range(i * i, najw + 1, i):
                if najm_dzielnik[j] == 0:
                    najm_dzielnik[j] = i
        i += 1
    
    for liczba in range(2,najw + 1):
        if najm_dzielnik[liczba] != 0 and najm_dzielnik[int(liczba / najm_dzielnik[liczba])] == 0:
            prefiks[liczba] += 1
        prefiks[liczba] += prefiks[liczba - 1]

    for i in range(zapytania):
        przedzial = przedzialy[i]
        pocz = przedzial[0] - 1
        kon = przedzial[1] 
        wyniki.append(prefiks[kon] - prefiks[pocz])

    for i in range(zapytania):
        print(str(wyniki[i]), sep = "/n")


polpierwsze()







































