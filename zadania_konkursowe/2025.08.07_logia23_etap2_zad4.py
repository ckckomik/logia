
def pamiec_absolutna():
    n = int(input())
    lista = list(map(int,input().split()))
    ruchy = 0
    czy_mamy = False
    idx = n * 2 - 1
    odkryte = []

    while idx > -1:
        if czy_mamy == True or lista[idx] in odkryte:
            ruchy += 1
            idx -= 1
            czy_mamy = False
            continue
        odkryte.append(lista[idx])
        idx -= 1
        if lista[idx] in odkryte and lista[idx] != lista[idx + 1]:
            czy_mamy = True
            
        elif lista[idx] == lista[idx + 1]:
            idx -= 1
        else:
            odkryte.append(lista[idx])
            idx -= 1
            
        ruchy += 1

    return ruchy


print(pamiec_absolutna())






































