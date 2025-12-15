
def pierwsze_Germain(a,b):
    wynik = 0
    lista = [1 for i in range(5_000_002)] # 1 = pierwsza
    lista[0] = -1
    lista[1] = -1
    
    for i in range(2,5_000_001):
        if lista[i] == 1:
            for j in range(i * 2,5_000_001,i):
                lista[j] = 0

    for i in range(a,b + 1):
        if lista[i] == 1:
            wynik += 1

    print(wynik)


##pierwsze_Germain(2,10)
pierwsze_Germain(2,5_000_000)
































