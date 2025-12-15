from math import *

def SZYFR(slowo,klucz):
    wynik = ""
    pary = []
    for i in range(26):
        for j in range(26):
            pary.append(chr(i + 97) + chr(j + 97))

    for i in range(0,len(slowo),2):
        idx_pary = int((ord(slowo[i])-97)) * 26 + ord(slowo[i+1])-97
        nowy_idx = (idx_pary + klucz) % 676
        wynik += pary[nowy_idx]

    print(wynik)




SZYFR("ab",1)
SZYFR("abrakadabraa",500)
SZYFR ("dzisiajjestkonkurs",487)	
