from math import *

def klocki(n):
    slownik = dict()
    ile = 1
    idx = 1

    while idx <= 10_000:
        for liczba in range(idx,idx + ile):
            slownik.update({liczba : "I"})
        idx += ile
        for liczba in range(idx,idx + ile):
            slownik.update({liczba : "IV"})
        idx += ile
        for liczba in range(idx,idx + ile):
            slownik.update({liczba : "III"})
        idx += ile
        ile += 1
        for liczba in range(idx,idx + ile):
            slownik.update({liczba : "II"})
        idx += ile 
        ile += 1

    print(slownik[n])
 

klocki(2)
klocki(17)
klocki(40)
klocki(10_000)





























