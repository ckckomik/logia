from math import *

def LC(s):
    wynik = ""
    n = len(s)
    for i in range(0,n,2):
        wynik += s[i] * int(s[i+1])
    print(wynik)


LC("a3n5z1")
LC("x7y0a1z2z1c4")
