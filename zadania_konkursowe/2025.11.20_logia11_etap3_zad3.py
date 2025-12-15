from math import *

def JAKIE(maxi,pytania):
    wynik = []
    liczby = []

    for pomyslana in range(1,maxi):
        klamstwa = 0
        for liczba,odp in pytania:
            if odp == "w" and (liczba < pomyslana) == False:
                klamstwa += 1
            elif odp == "m" and (liczba > pomyslana) == False:
                klamstwa += 1
            elif odp == "r" and liczba != pomyslana:
                klamstwa += 1
        if klamstwa <= 1:
            liczby.append(pomyslana)
    if len(liczby) > 0:
        for i in range(len(liczby)):
            liczba = liczby[i]
            if i == 0:
                wynik.append([liczba,liczba])
            else:
                if (liczba - liczby[i-1]) == 1:
                    wynik[-1][1] += 1
                else:
                    wynik.append([liczba,liczba])
    print(wynik)


JAKIE(10,[[5,"m"],[2,"w"],[4,"m"],[1,"w"]])
JAKIE(10,[[5,"m"],[2,"w"],[1,"w"],[6,"r"]])


































