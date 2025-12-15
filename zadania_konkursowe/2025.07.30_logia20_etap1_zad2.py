from math import *

def ile(lista):
    wynik = 0
    for i in range(len(lista)):
        tablica = list(str(lista[i]))
        tablica = list(map(int,tablica))
        iloczyn = 1
        for j in tablica:
            iloczyn *= j
        if sum(tablica) == iloczyn:
            wynik +=  1

    return wynik

print(ile([7, 13, 1122, 111, 52, 52111]))
print(ile([11, 1000, 123]))
print(ile([321, 152, 2141, 4211]))































