from math import *

def ILEZ(slowo):
    samogloski = "aeiouy"
    wynik = 0
    idxy = []

    for i in range(len(slowo)):
        if slowo[i] in samogloski:
            idxy.append(i)

    if len(idxy) == 0 or len(idxy) == 1:
        return -2 + len(idxy)

    pocz = min(idxy)
    kon = max(idxy)

    return abs(pocz - kon) - 1


print(ILEZ("hokuspokus"))
print(ILEZ("klucz"))
print(ILEZ("xxx"))
