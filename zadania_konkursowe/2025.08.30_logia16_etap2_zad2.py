from math import *

def spr(slowo):
    wynik = 0
    dlugosc = 0
    prefi = 0
    licznik_od_ost_a_lub_b = 0
    chcemy = "a"

    for i in range(len(slowo)):
        if slowo[i] == chcemy:
            if chcemy == "a":
                chcemy = "b"
            else:
                chcemy = "a"
            dlugosc += 1
            licznik_od_ost_a_lub_b = 0
            
        elif slowo[i] in ["a","b"]:
            dlugosc -= licznik_od_ost_a_lub_b
            if slowo[i] == "a":
                chcemy = "b"
            else:
                chcemy = "a"
            if chcemy == "b" and i == len(slowo) - 1:
                dlugosc -= licznik_od_ost_a_lub_b - 1
            wynik = max(wynik,dlugosc)
            dlugosc = licznik_od_ost_a_lub_b
            licznik_od_ost_a_lub_b = 0
    
        else:
            licznik_od_ost_a_lub_b += 1
            dlugosc += 1

    


    print(wynik)




##spr("balon")
spr('abrakadabra')
##spr('arbuz')


































