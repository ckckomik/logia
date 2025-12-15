
def klocki():
    n = int(input())
    lista = []
    liczba_elementow = 0
    for i in range(n):
        h,m = list(map(int,input().split()))
        lista.append([h,m])
        liczba_elementow += m
        
    wynik = 0
    lista = sorted(lista,key = lambda x: x [0])
    wymaganie = int(input())
    wysokosc = 0

    for i in range(liczba_elementow):
        if wysokosc == wymaganie:
            break
        
        dodal = False
        for j in range(len(lista) - 1, - 1, - 1):
            suma = wysokosc + lista[j][0]
            if suma < wymaganie and lista[j][1] > 0 and lista[0][0] > wymaganie - suma:
                continue
            if suma <= wymaganie and lista[j][1] > 0:
                wysokosc += lista[j][0]
                lista[j][1] -= 1
                wynik += 1
                dodal = True
                break

        if dodal == False:
            return - 1

    return wynik


print(klocki())






























