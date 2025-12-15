from math import *

def lider_drugiego_st(liczby):
    kandydat1 = 25
    kandydat2 = 12
    licznik1 = 0
    licznik2 = 0
    
    for i in liczby:
        if i == kandydat1:
            licznik1 += 1
        else:
            licznik1 -= 1
        if licznik1 < 0:
            licznik1 = 1
            kandydat1 = i+

        if i == kandydat2:
            licznik2 += 1
        else:
            licznik2 -= 1
        if licznik2 < 0:
            licznik2 = 1
            if kandydat1 != i:
                kandydat2 = i

    licznik2 = liczby.count(kandydat2)
    licznik1 = liczby.count(kandydat1)
    
    if licznik2 > len(liczby) /3:
        return kandydat2

    if licznik1 > len(liczby) /3:
        return kandydat1
    

liczby = [5,1,3,2,2] 
print(lider_drugiego_st(liczby))



































