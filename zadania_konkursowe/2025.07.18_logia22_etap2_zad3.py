from math import *

def podzielniki(liczba):
    wynik = [1]
    teraz = liczba
    podzielnik = 2
    while teraz != 1 and podzielnik < liczba:
        if teraz % podzielnik == 0:
            wynik.append(int(teraz/podzielnik))
            wynik.append(podzielnik)
            wynik.append(liczba / teraz)
            teraz = teraz / podzielnik
        else:
            podzielnik+=1
            
    wynik = set(list(map(int,wynik)))
    return wynik

def liczby_Janka(liczba):
    znalezione_liczby = []
    spr_liczba = liczba + 1
      
    while len(znalezione_liczby)<5:
        podz = podzielniki(spr_liczba)
        if podz == {1}:
            spr_liczba +=1
            continue
        srednia = (sum(podz))/len(podz)
        pierwiastek = sqrt(spr_liczba)
        if srednia < pierwiastek:
            print(podz)
            znalezione_liczby.append(spr_liczba)
        spr_liczba +=1

    print(*znalezione_liczby)




##liczby_Janka(10**8)
liczby_Janka(40)
liczby_Janka(302)
liczby_Janka(1200)












































