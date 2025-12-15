def obj_dolka(lewa_wys,miedzy,prawa_wys):
    mniejsza = min(lewa_wys,prawa_wys)
    wynik = 0
    for i in miedzy:
        wynik += mniejsza - i

    return wynik

def prawy_szczyt(idx,lista):
    szukana_wys = lista[idx]

    for przeszukiwana_wys in range(szukana_wys,0,-1):
        for i in range(idx +1,len(lista)):
            if lista[i] >= przeszukiwana_wys:
                return i 
    return -1

def gory_Bajtocji(lista):
    lewa_wys = lista[0]
    lewy_idx = 0
    prawa_wys = 0
    miedzy = []
    objetosc = 0
    
    if len(lista) < 3:
        return 0

    lewa_wys = lista[0]
    
    for prawy_idx in range(1,len(lista)):
        if prawy_idx <= lewy_idx:
            continue
        szukany_pr = prawy_szczyt(lewy_idx,lista)
        if szukany_pr - lewy_idx == 1: 
            lewa_wys = lista[prawy_idx]
            lewy_idx = prawy_idx
            continue
        if szukany_pr == -1:
            return objetosc
        miedzy = []
        for m in range(lewy_idx +1,szukany_pr):
            miedzy.append(lista[m])

        prawa_wys = lista[szukany_pr]
        objetosc += obj_dolka(lewa_wys,miedzy,prawa_wys)
        lewa_wys = lista[szukany_pr]
        lewy_idx = szukany_pr

    return objetosc       
 

lista = list(map(int,input().split()))
print(gory_Bajtocji(lista))

lista = [10,9,8]
print(gory_Bajtocji(lista))

lista = [10,8,9]
print(gory_Bajtocji(lista))

lista = [10]
print(gory_Bajtocji(lista))

lista = [0]
print(gory_Bajtocji(lista))

lista = [5,6]
print(gory_Bajtocji(lista))

lista = [10,0,0,10]
print(gory_Bajtocji(lista))


























