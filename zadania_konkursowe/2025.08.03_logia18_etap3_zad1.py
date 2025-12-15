from math import *

def pds(napis):
    wynik = 0

    for pocz in range(len(napis) -4):
        for kon in range(pocz+4,len(napis),1):
            print(napis[pocz:int(kon-2)])
            print(napis[int(kon-2):kon])
            print()

    print(wynik)



pds("babaababb")




































