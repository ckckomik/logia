from math import *

def szyfr_kolumnowy():
    tekst_jawny,klucz = input().split()
    haslo = []
    liczba = 1
    kolejnosc = []
    wynik_temp = [""] * len(klucz)
    wynik = ""
    
    for i in klucz:
        haslo.append([i,liczba,0])
        liczba += 1

    haslo = sorted(haslo,key= lambda x: x[0])
    liczba = 0
    for i in range(len(klucz)):
        haslo[i][2] = liczba
        liczba += 1
        
    haslo = sorted(haslo,key= lambda x: x[1])

    for i in range(len(klucz)):
        kolejnosc.append(haslo[i][2]) 

    kolumna = 0
    
    for i in range(len(tekst_jawny)):
        wynik_temp[kolumna] += tekst_jawny[i]
        if kolumna < len(klucz)-1:
            kolumna += 1
        else:
            kolumna = 0

    for i in range(len(klucz)):
        wynik += wynik_temp[kolejnosc[i]]
    
    return wynik
    

print(szyfr_kolumnowy())




































