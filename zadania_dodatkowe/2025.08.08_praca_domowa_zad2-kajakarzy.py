
def kajakarzy():
    w = int(input())
    n = int(input())
    lista = []
    ile_mamy = 0
    najw = n - 1
    najm = 0
    wynik = 0
    
    for i in range(n):
        lista.append(int(input()))
    lista = sorted(lista)
    while ile_mamy <= n-1:
        if lista[najw] + lista[najm] <= w:
            wynik += 1
            najm += 1
            najw -= 1
            ile_mamy += 2
        else:
            wynik += 1
            najw -= 1
            ile_mamy += 1

    return wynik    


print(kajakarzy())































