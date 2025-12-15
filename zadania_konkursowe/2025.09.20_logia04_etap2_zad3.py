from math import *

def SZYFR(slowo,klucz1,klucz2):
    wynik = ""
    alfabet = "abcdefghijklmnopqrstuvwxyz" * 3
    samogloski = "aeiouy"
    n = len(slowo)

    for i in range(n):
        idx = alfabet.index(slowo[i])
        if slowo[i] in samogloski:
            o_ile = klucz1 % 26
        else:
            o_ile = klucz2 % 26
        wynik += alfabet[idx + o_ile]
        
    return wynik        



print(SZYFR("abrakadabra",1,2))
print(SZYFR("axeyiz",2,4))



















