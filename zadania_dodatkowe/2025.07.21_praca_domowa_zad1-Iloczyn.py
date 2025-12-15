from math import *

def iloczyn(lista):
    lista = sorted(lista)

    if lista[0] * lista[1] * lista[-1]> lista[-1] * lista[-2] * lista[-3]:
        wynik = lista[0] * lista[1] * lista[-1]
    else:
        wynik = lista[-1] * lista[-2] * lista[-3]
        
    return wynik


n = int(input())
lista = list(map(int, input().split()))




























