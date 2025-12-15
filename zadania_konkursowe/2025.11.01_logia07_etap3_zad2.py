from math import *

def LICZPAL(liczby):
    wynik = []

    for i in range(len(liczby)):
        suma = liczby[i]
        ile = 0
        while str(suma)[::-1] != str(suma):
            ile += 1
            a = suma
            b = int(str(suma)[::-1])
            suma = a + b
        wynik.append([suma,ile])
        
    return wynik
    


print(LICZPAL([76,28,87,88]))






















