from math import *

def SUMACYFR(lp):
    wynik = 0
    dl = len(lp)

    for i in range(dl):
        for j in lp[i]:
            if j in "0123456789":
                wynik += int(j)
    print(wynik)


SUMACYFR(["Ala","ma","5","kotów","i","12","psów"])
SUMACYFR(["1","[a", "5b5","c-23","d8","6e","[[x5]]","abc2def"])


























