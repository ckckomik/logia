from math import *

def ILEZMIAN(lot1,lot2):
    wynik = 0
    numerki = "0123456789"

    for i in range(7):
        if lot1[i] != lot2[i]:
            if lot1[i] in numerki:
                opcja1 = abs(ord(lot1[i]) - ord(lot2[i]))
                opcja2 = abs(10 - opcja1)
            else:
                opcja1 = abs(ord(lot1[i]) - ord(lot2[i]))
                opcja2 = abs(26 - opcja1)
            wynik += min(opcja1,opcja2)

    print(wynik)
    


ILEZMIAN("WAW1230","WAW1301")
ILEZMIAN("WAW1230","AMS1240")

ILEZMIAN("WAW0425","ZRH2012") #moje

##    wynik = 0
##    alfabet = ""
##    numerki = "0123456789" * 3
##
##    for i in range(26):
##        alfabet += chr(i + 65)
##    alfabet *= 3
##
##    for i in range(7):
##        if lot1[i] != lot2[i]:
##            if lot2[i] in numerki:
##                szukana = lot2[i]
##                idx_lotu1 = numerki.index(lot1[i])
##                znaleziona_przod = numerki.index(szukana)
##                znaleziona_tyl = numerki[idx_lotu1 : len(numerki)].index(szukana)
##                roznica1 = abs(idx_lotu1 - znaleziona_przod)
##                roznica2 = abs(idx_lotu1 - znaleziona_tyl)
##                wynik += min(roznica1,roznica2)
##            else:
##                szukana = lot2[i]
##                idx_lotu1 = alfabet.index(lot1[i])
##                znaleziona_przod = alfabet.index(szukana)
##                znaleziona_tyl = alfabet[idx_lotu1 : len(alfabet)].index(szukana)
##                roznica1 = abs(idx_lotu1 - znaleziona_przod)
##                roznica2 = abs(idx_lotu1 - znaleziona_tyl)
##                wynik += min(roznica1,roznica2)
##
##    print(wynik)







