from math import *

def papadam():
    napis = input()
    litery = "papadam"
    idx = 0
    wynik = 0

    for i in range(len(napis)):
        if napis[i] == litery[idx]:
            if idx == 6:
                idx = 0
                wynik += 1
            else:
                idx += 1

    return wynik

print(papadam())




























