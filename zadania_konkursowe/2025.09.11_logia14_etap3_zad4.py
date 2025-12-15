from math import *

def ilesam(zamowienia,auta):
    wynik = 0
    idx_auta = -1
    idx_zam = 0
    dostawione = False
    n = len(zamowienia)

    while dostawione == False:
        wynik += 1
        idx_auta += 1
        miejsce = auta[idx_auta]

        while miejsce >= zamowienia[idx_zam][1] or zamowienia[idx_zam][0] == 0:
            if zamowienia[idx_zam][0] == 0:
                idx_zam += 1
                if idx_zam == n:
                    dostawione = True
                    break
            else:
                miejsce -= zamowienia[idx_zam][1]
                zamowienia[idx_zam][0] -= 1
            
    print(wynik)



ilesam([[4, 5], [2, 2], [1, 20]],[17, 25, 25, 17, 25])

ilesam ([[20 ,1],[2, 5],[1, 3],[2 ,7]], [25 ,10 ,10 ,10 ,10 ,10])





















