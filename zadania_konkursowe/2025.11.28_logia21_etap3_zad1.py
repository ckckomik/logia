from math import *

def literowanie(n):
    wynik = ""
    for i in n:
        if i in "17":
            wynik += "C"
        elif i in "249":
            wynik += "N"
        elif i in "368":
            wynik += "Z"
        elif i == "5":
            wynik += "B"
    return wynik

def naszyjniki():
    wejscie = str(input())
    liczba = str(int(wejscie))
    literki = literowanie(liczba)
    
    while literki != literki[::-1]:
        liczba = str(int(liczba) + 1)
        for i in range(len(liczba)):
            if liczba[i] == "0":
                liczba = liczba[0:i] + "1" * (len(liczba)-i)
        literki = literowanie(liczba)

    return liczba


print(naszyjniki())

















