from math import *

def rekurencja(im,ik,m,k,czesc2,teraz_cz2):
    trasa = []
##    print()

    while im < len(m) and m[im] != k[ik]:
        trasa.append(m[im])
        im += 1
    if im < len(m):
        trasa.append(m[im])
    im += 1
    if im >= len(m) or (m[im] in czesc2 and teraz_cz2 == False):
        return trasa[::-1]
    else:
##        print(trasa)
        #gdzies sie zadrzewilo
        while k[ik] in trasa:
            temp = trasa.index(k[ik])
            trasa.pop(temp)
            trasa.append(k[ik])
            ik += 1
        #nowy dead - end
##        print(trasa)
        trasa.pop(trasa.index(k[ik-1]))
##        print(trasa)
        trasa.append(rekurencja(im,ik,m,k,czesc2,teraz_cz2))
        trasa.append(k[ik-1])
##        print(trasa)
        
    return trasa


def opis(m,k):
    p = []
    ik = 0
    im = 1
    stolica = m[0]
    idx = k.index(stolica)
    istnieje = idx != len(k)-1
    czesc2 = k[idx+1 : len(k)]
    
    p = rekurencja(im,ik,m,k,czesc2,False)
    ik = idx + 1
    for i in range(len(m)):
        if m[i] in czesc2:
            im = i
            break
        
    p.append(rekurencja(im,ik,m,k,czesc2,True))
    p.append(stolica)
    print(p)



opis([4,2,1,3,5,6],[1,2,3,4,6,5])
opis([1,2,4,5,3,6,7],[4,2,5,1,6,3,7])
opis([1,2,4,3],[4,2,1,3])

#wlasne:
opis([0,1,2,3,4,5,6,7,8],[4,3,2,5,1,0,8,7,6])





















