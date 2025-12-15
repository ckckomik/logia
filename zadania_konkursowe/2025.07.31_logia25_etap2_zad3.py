from math import *

def krolik():
    g = int(input())
    dolki = list(map(int,input().split()))
    wynik = 0
    czy_poglebil = False

    for i in dolki:
        if i < g:
            czy_poglebil = True
            wynik += int(g - i)

    if czy_poglebil == False:
        najm = min(dolki)
        for i in dolki:
            if najm == i:
                wynik += int(i - g)

    return wynik


print(krolik())
print(krolik())
print(krolik())




























