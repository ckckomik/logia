from math import *

def ms(n,zabudowane):
    wynik = []
    max_liczba = 0
    dzialki = [i for i in range(n * n)]
    wiersze = []
    lista = []

    for i in range(0,n * n,n):
        wiersze.append(dzialki[i : i + n])

    for i in range(n * n):
        if i + 1 in zabudowane:
            lista.append("x")
        else:
            lista.append(" ")

    for i in range(n * n):
        liczba = 0
        nad_jest_rzad = i + n < n * n - 1
        if lista[i] != "x":
            if i % n == 0: # lewy skr
                if lista[i + 1] == "x":
                    liczba += 1
                if nad_jest_rzad and lista[i + n] == "x":
                    liczba += 1
                if i >= n and lista[i - n] == "x":
                    liczba += 1
                    
            elif i % (n - 1) == 0 and abs(i - i % n) == 0: # prawy skr
                if lista[i - 1] == "x":
                    liczba += 1
                if nad_jest_rzad and lista[i + n] == "x":
                    liczba += 1
                if i >= n and lista[i - n] == "x":
                    liczba += 1

            else:
                if lista[i - 1] == "x":
                    liczba += 1
                if nad_jest_rzad and lista[i + n] == "x":
                    liczba += 1
                if nad_jest_rzad and lista[i + 1] == "x":
                    liczba += 1
                if i >= n and lista[i - n] == "x":
                    liczba += 1
                    
            if liczba > max_liczba:
                max_liczba = liczba
                wynik = [i + 1]
            elif liczba == max_liczba:
                wynik.append(i + 1)

    print(wynik)



ms(4,[9,10,14])
ms(3,[4,5,6])
                #moje
ms(2,[1,2,3,4]) #odp popr. = pusta
ms(3,[6])       #odp popr. = [3,5,9]
ms(2,[1,2])     #odp popr = [3,4]
ms(2,[3,10])    #odp popr = [1,4] podchwutliwe dalam bo 10 jest poza n * n 
ms(3,[3,10])    #odp popr. = [2,6]
ms(10,[i for i in range(1,100)]) #odp popr. = 100
































