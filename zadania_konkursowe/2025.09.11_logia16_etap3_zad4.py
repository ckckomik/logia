from math import *

def lnp(n,wier,kol):
    wynik = n * n
    wiersze = [[0 for i in range(n + 2)]]
    wiersze.append([1 for i in range(n)])
    wiersze[1].insert(0,0)
    wiersze[1].append(0)
    wier = n - wier + 1
    print(wier)

    for i in range(2,n + 1):
        wiersze.append(wiersze[1])
        
    wiersze.append(wiersze[0])
    print(wiersze)
    kier = "right"
    for i in range(n * n):
##        print(wier,kol)
        wynik -= 1
        if wiersze[wier][kol] == 0:
            czy = True
        else:
            czy = False
            
        wiersze[wier][kol] = 0 # ustawiam bo nie moze 2 razy na tym samym
        if kier == "right":
            if czy == False and wiersze[wier][kol + 1] == 1:
                kol += 1
            if czy:
                if :
                    wynik += 
            elif wiersze[wier - 1][kol] == 1:
                kier = "down"
                wier -= 1
            else:
                break
        elif kier == "down":
            if czy == False and wiersze[wier - 1][kol] == 1:
                wier -= 1
            elif wiersze[wier][kol - 1] == 1:
                kier = "left"
                kol -= 1
            else:
                break
        elif kier == "left":
            if czy == False and wiersze[wier][kol - 1] == 1:
                kol -= 1
            elif wiersze[wier + 1][kol] == 1:
                wier += 1
                kier = "up"
            else:
                break
        else:
            if czy == False and wiersze[wier + 1][kol] == 1:
                wier += 1
            elif wiersze[wier][kol + 1] == 1:
                kol += 1
                kier = "right"
            else:
                break

    print(wynik)




lnp(4,1,2)
##lnp(4,3,1)
##lnp(4,4,4)









