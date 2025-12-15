from math import *

def opis(m,k):
    if len(m) == 0:
        return ""
    rodzic = m[0]
    idx = k.index(rodzic)
    lewe_k = k[0:idx]
    prawe_k = k[idx+1:len(k)]
    ile_lewych = len(lewe_k)
    lewe_m = m[1:ile_lewych+1]
    prawe_m = m[ile_lewych+1:len(m)]
    wynik = list(map(int,  str("".join(map(str,opis(lewe_m,lewe_k)))) + str("".join(map(str,opis(prawe_m,prawe_k))) + str(rodzic))))
    return wynik


print(opis([4,2,1,3,5,6],[1,2,3,4,6,5]))
print(opis([1,2,4,5,3,6,7],[4,2,5,1,6,3,7]))
print(opis([1,2,4,3],[4,2,1,3]))


















