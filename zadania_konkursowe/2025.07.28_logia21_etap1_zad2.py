from math import *

def trzy_mnozniki():
    n = int(input())
    napis = str(n)
    najw = 0
    for i in range(2,len(napis)):
        if (int(napis[i-2]) * int(napis[i-1]) * int(napis[i])) > najw:
            najw = (int(napis[i-2]) * int(napis[i-1]) * int(napis[i]))

    return najw

print(trzy_mnozniki())




































