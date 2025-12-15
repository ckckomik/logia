from math import *

def KOD(s):
    samogloski = "aeiouy"
    dl = len(s)
    idx = 0
    wynik = ""

    for i in range(0,dl):
        if i == 0 or i == dl-1:
            wynik += s[idx]
            idx += 1
            continue
        if s[idx - 1] not in samogloski and s[idx] not in samogloski:
            if s[idx + 1] in samogloski:
                wynik += s[idx]
        else:
            wynik += s[idx]
            if s[idx] in samogloski:
                wynik += s[idx]
        idx += 1

    print(wynik)



KOD("abrakadabra")
KOD("skrzynka")
KOD("warsztat")








