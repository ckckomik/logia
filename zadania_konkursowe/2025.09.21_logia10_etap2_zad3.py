from math import *

def DROGA(linie,p1,p2):
    wynik = 10_000
    n = len(linie)

    for i in range(n):
        linia = linie[i]
        dl = len(linia)
        pocz = -1
        kon = -1
        for j in range(dl):
            if linia[j] == p1:
                pocz = j
            if linia[j] == p2:
                kon = j
        kandydat = abs(kon - pocz)
        wynik = min(wynik,kandydat)

    if wynik == 10_000:
        return -1
    return wynik
        


print(DROGA([[1,2 ,3 ,4 ,5],[6, 5, 4, 9, 8, 5, 2],[1,6 ,5 ,8 ,9]],1,5))
print(DROGA([[2, 4, 3 ,1],[4, 2 ,1 ,3]],2,1))
print(DROGA([[4, 3, 2, 1],[3,2]],2,3))




































