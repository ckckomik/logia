from math import *

def sfeniczne():
    n = 10_000
    wynik = []
    pierwsze = []
    najm1 = 10 ** 25
    najm2 = 10 ** 25
    najm3 = 10 ** 25
    temp = [najm1,najm2,najm3]
    posort = temp.copy()

    for i in range(2,n):
        czy_p = True
        for j in range(2,n // 2 + 2):
            if i % j == 0 and i != j:
                czy_p = False
                break 
        if czy_p:
            pierwsze.append(i)

    liczba = len(pierwsze)
    
    for i in range(0,liczba - 2):
        for j in range(i + 1, liczba - 1):
            licznik = 0
            temp = posort.copy()
            for k in range(j + 1, liczba):
                iloczyn = pierwsze[i] * pierwsze[j] * pierwsze[k]
                
                if (licznik >= 3 and iloczyn > n) or k == liczba - 1:
                    temp.append(iloczyn)
                    licznik += 1
                    posort = sorted(temp)
                    for monia in range(licznik):
                        posort.pop(- 1)

                    break
                
                if iloczyn > n:
                    licznik += 1
                    temp.append(iloczyn)
                
    return posort


print(sfeniczne())
##print("KONIEC")




































