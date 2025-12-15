import copy

def rekurencja(lk,kol,poprzedni):
    if lk.count(0) == len(lk):
        return [kol]
    mozliwosci = []
    
    if kol == "r":
        lk[0] -= 1
    elif kol == "g":
        lk[1] -= 1
    elif kol == "b":
        lk[2] -= 1
    else:
        lk[3] -= 1

    if lk.count(0) == len(lk):
        return [kol]

    x = copy.copy(lk)
        
    if lk[0] > 0 and kol != "r":
        poprz = rekurencja(lk,"r",kol)
        for i in poprz:
            mozliwosci.append(kol + i)

    lk = copy.copy(x)
    if lk[1] > 0 and kol != "g":
        poprz = rekurencja(x,"g",kol)
        for i in poprz:
            mozliwosci.append(kol + i)

    x = copy.copy(lk)
    
    if lk[2] > 0 and kol != "b":
        poprz = rekurencja(lk,"b",kol)
        for i in poprz:
            mozliwosci.append(kol + i)

    lk = copy.copy(x)

    if lk[3] > 0 and kol != "y":
        poprz = rekurencja(x,"y",kol)
        for i in poprz:
            mozliwosci.append(kol + i)
    return mozliwosci

def KULKI(lk):
    wyniki = []
    kopia = copy.copy(lk)
    if lk[0] > 0: 
        wyniki.append(rekurencja(lk,"r",None))
        
    lk = copy.copy(kopia)
    
    if lk[1] > 0:
        wyniki.append(rekurencja(kopia,"g",None))

    kopia = copy.copy(lk)
        
    if lk[2] > 0:
        wyniki.append(rekurencja(lk,"b",None))

    lk = copy.copy(kopia)
        
    if lk[3] > 0:
        wyniki.append(rekurencja(kopia,"y",None))

    wynik = []
    for i in range(len(wyniki)):
        for j in wyniki[i]:
            wynik.append(j)

    print(sorted(wynik))


KULKI([2,1,1,0])







































