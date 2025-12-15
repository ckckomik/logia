from math import *

def SZYFR(ls,klucz):
    ciag = ""
    wynik = ""
    for s in range(len(ls)):
        ciag += ls[s]
        if s != len(ls) - 1:
            ciag += " "
    dl = len(ciag)
    alfabet = "abcdefghijklmnopqrstuvwxyz " * 3
    for i in range(dl):
        idx = alfabet.index(ciag[i])
        lit = alfabet[idx + klucz % 27]
        wynik += lit
    if wynik != "" and wynik[0] == " ":
        wynik = wynik[1:len(wynik)]
    if wynik != "" and wynik[-1] == " ":
        wynik = wynik[0:len(wynik)-1]
    return wynik


print(SZYFR(["hokus","pokus","abrakadabra"],26))
print(SZYFR(["zuzia","je","szczaw"],1))
#wlasne:
print(SZYFR(["a"],26))
print(SZYFR(["a"],27))



















































