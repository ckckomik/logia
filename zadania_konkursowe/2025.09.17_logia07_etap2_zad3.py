from math import *

from math import *

def liczbowanie(literki):
    dl = len(literki)
    liczba = ""
    for i in range(dl):
        if literki[i] == "a":
            liczba += "0"
        if literki[i] == "b":
            liczba += "1"
        if literki[i] == "c":
            liczba += "2"
        if literki[i] == "d":
            liczba += "3"
        if literki[i] == "e":
            liczba += "4"
        if literki[i] == "f":
            liczba += "5"
        if literki[i] == "g":
            liczba += "6"
        if literki[i] == "h":
            liczba += "7"
        if literki[i] == "i":
            liczba += "8"
        if literki[i] == "j":
            liczba += "9"
    return liczba

def SUMAS(s1,s2):
    wynik = ""
    s1 = int(liczbowanie(s1))
    s2 = int(liczbowanie(s2))
    suma = s1 + s2
    alfabet = ["a","b","c","d","e","f","g","h","i","j"]
    suma = str(suma)

    for i in range(len(suma)):
        if suma[i] == "0":
            wynik += "a"
        if suma[i] == "1":
            wynik += "b"
        if suma[i] == "2":
            wynik += "c"
        if suma[i] == "3":
            wynik += "d"
        if suma[i] == "4":
            wynik += "e"
        if suma[i] == "5":
            wynik += "f"
        if suma[i] == "6":
            wynik += "g"
        if suma[i] == "7":
            wynik += "h"
        if suma[i] == "8":
            wynik += "i"
        if suma[i] == "9":
            wynik += "j"

    return wynik





print(SUMAS("j","j"))
print(SUMAS("baab","jjj"))













