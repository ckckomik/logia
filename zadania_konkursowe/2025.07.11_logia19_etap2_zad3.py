from math import *

def wiersz(ktory_wiersz):
    wynik=[""]*26
    for literka in range(26):
        if ord("A")+literka+ktory_wiersz-1<=ord("Z"):
            wynik[literka]=chr(ord("A")+literka+ktory_wiersz-1)
        else:
            wynik[literka]=chr(ord("A")+literka+ktory_wiersz-1-26)
    return(wynik)

def kolumna(ktora_kolumna):
    return(wiersz(ktora_kolumna))

def deszyfr(szyfrogram,klucz):
    #przedl klucz
    klucz=len(szyfrogram)//len(klucz)*klucz+klucz
    liczba=0
    idx=-1    
    for lit_szyfr in szyfrogram:
        idx+=1
        lit_k=klucz[idx]
        kol=kolumna(ord(lit_k)-ord("A")+1)
        wier=kol.index(lit_szyfr)+1
        print(wiersz(wier)[0],end='')
    print()

deszyfr("ZZGUAVCZI","LOGIA")
deszyfr("CGSMURRBO", "KRET")
deszyfr("REALMADRID","BARCELONA")




























