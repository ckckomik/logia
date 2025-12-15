from math import *

def KIEDY(x,y,z):
    co_ile = z
    krok_gora = x
    krok_dol = y
    wynik = 0
    wysokosc = 0
    wys_polek = []
    
    for i in range(co_ile - 1,1000,co_ile):
        wys_polek.append(i)        

    while wysokosc < 1000:
        wynik += 1
        spadl = 0
        wysokosc += krok_gora
        if wysokosc >= 1000:
            break
        while spadl < krok_dol:
            if wysokosc in wys_polek:
                break
            spadl += 1
            wysokosc -= 1
            
    print(wynik)


KIEDY(300,100,100)
KIEDY(5,3,2)

KIEDY(1000,1,1) #moje
KIEDY(1,1,1)
KIEDY(2,1,1)











