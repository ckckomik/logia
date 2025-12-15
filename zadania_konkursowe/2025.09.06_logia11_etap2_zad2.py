from math import *

def ILEP(s):
    slowo = s
    palindromy = []
    wynik = 0
    temp_slowo = list(slowo)
    dl = len(temp_slowo)

    for pocz in range(dl):
        for kon in range(pocz + 1,dl + 1):
            dl = len(temp_slowo)
            fragment = temp_slowo[pocz : kon]
            fragment = "".join(map(str,fragment))
            if fragment == fragment[::-1]:
                wynik += 1

    print(wynik)



ILEP("kajak")
ILEP("mama")

ILEP("monia") #moje
ILEP("ABCBA")
ILEP("M")



















