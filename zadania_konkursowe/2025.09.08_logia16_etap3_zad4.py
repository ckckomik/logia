from math import *

def lnp(n,wier_pocz,kol_pocz):
    wynik = n * n
    odwiedzone = [] # albo to na ktorym start
    wier_pocz -= 1 #idxy
    kol_pocz -= 1
    kierunek = "wschod"
    pola = [i for i in range(n ** 2)]
    wiersze = []
    pozycja =[wier_pocz,kol_pocz]

    for i in range(0,n * n,n):
        wiersze.append(pola[i : i + n])

    print(wiersze)
    
    while wynik > 0:
        if pozycja in odwiedzone:
            break
        wynik -= 1
        

        

                
    print(wynik)








lnp(4,1,2)
##if pozycja in odwiedzone:
##            break
##        odwiedzone.append(pozycja)
##        wynik -= 1
##        if kierunek == "polnoc":
##            if pozycja[0] < n - 1:
##                pozycja[0] += 1
##            else:
##                if pozycja[1] < n - 1:
##                    kierunek = "wschod"
##                    pozycja[1] += 1
##                else:
##                    break
##        elif kierunek == "wschod":
##            if pozycja[1] < n - 1:
##                pozycja[1] += 1
##            else:
##                if pozycja[0] > 1:
##                    kierunek = "poludnie"
##                    pozycja[0] -= 1
##                else:
##                    break
##                
##        elif kierunek == "poludnie":
##            if pozycja[0] > 0:
##                pozycja[0] -= 1
##            else:
##                if pozycja[1] > 1:
##                    kierunek = "zachod"
##                    pozycja[1] -= 1
##                else:
##                    break
##
##        else:
##            if pozycja[1] > 0:
##                pozycja[1] -= 1
##            else:
##                if pozycja[0] < n - 1:
##                    kierunek = "polnoc"
##                    pozycja[0] -= 1
##                else:
##                    break
