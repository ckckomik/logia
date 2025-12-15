from math import *

def ile(lista):
    lista= list(map(int,lista))
    wynik=0
    for liczba in lista:
        cyfry=list(str(liczba))
        iloczyn=prod(map(int,cyfry))
        if iloczyn==sum(map(int,cyfry)):
            wynik+=1
    print(wynik)

ile([7,13,1122,111,52,52111])
ile([11,1000,123])
ile([321,152,2141,4211])














