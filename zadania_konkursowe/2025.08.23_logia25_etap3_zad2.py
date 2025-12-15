from math import *

def szyfrowanie():
    n = 6
    zolte_pola = [1,4,8,12,15,20,23,30,34]
    szyfr = "cxrizboeaxwkdwaaajwwgnasikzlezoy.afa"
    haslo = []
    kolumny = [["" for j in range(n)]for i in range(n + 1)]
    wiersze = [[]for i in range(n)]
    idx = 0

    for i in range(n ** 2):
        if i % (n) == 0 and i != 0:
            idx += 1
        wiersze[idx].append(szyfr[i])
    
    szyfr_kopia = szyfr

    for i in range(4):
        for pole in range(len(zolte_pola)):
            haslo.append(szyfr_kopia[zolte_pola[pole] - 1])
            print(szyfr_kopia[zolte_pola[pole]],pole,haslo)
##        print(kolumny,i)
        for nr_wiersza in range(n):
            for element in range(n):
                kolumny[nr_wiersza][element] = wiersze[nr_wiersza][element] 
##        print(haslo)
##        print(kolumny,end = "\n" )
##        print(kolumny)
##        wiersze = kolumny
##        print(kolumny)
##        print(kolumny)
        for wierszyk in range(n):
            for ktora in range(n):
                elem_kolumny = kolumny[ktora][- 1 - wierszyk]
##                print(elem_kolumny)
                wiersze[wierszyk][ktora] = elem_kolumny
        szyfr_kopia = ""

        for j in range(n):
            szyfr_kopia += "".join(map(str,wiersze[j]))

        print(szyfr_kopia)
##        print(szyfr_kopia,"szyfr kopia")
         
##    print("\n" * 2 ,szyfr_kopia)
##        print(wiersze)
##        print()
##        print(kolumny)
##        print()
##
    print(haslo)










szyfrowanie()















##    for i in range(4):
##        for pole in range(len(zolte_pola)):
##            haslo.append(szyfr_kopia[zolte_pola[pole]])
##            print(szyfr_kopia[zolte_pola[pole - 1]],pole)
####        print(kolumny,i)
##        for nr_wiersza in range(n):
##            for element in range(n):
##                kolumny[nr_wiersza][element] = wiersze[nr_wiersza][element] 
####        print(haslo)
####        print(kolumny,end = "\n" )
####        print(kolumny)
####        wiersze = kolumny
####        print(kolumny)
####        print(kolumny)
##        for wierszyk in range(n):
##            for ktora in range(n):
##                elem_kolumny = kolumny[ktora][- 1 - wierszyk]
####                print(elem_kolumny)
##                wiersze[wierszyk][ktora] = elem_kolumny
##        szyfr_kopia = ""
##
##        for j in range(n):
##            szyfr_kopia += "".join(map(str,wiersze[j]))
##
##        print(szyfr_kopia)
####        print(szyfr_kopia,"szyfr kopia")
##         
####    print("\n" * 2 ,szyfr_kopia)
####        print(wiersze)
####        print()
####        print(kolumny)
####        print()
####
##    print(haslo)












