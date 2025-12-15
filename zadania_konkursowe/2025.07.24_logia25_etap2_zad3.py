def krolik():
    g = int(input())
    lista = list(map(int,input().split()))
    wynik = 0
    czy_poglebiono = False

    for i in range(len(lista)):
        if lista[i] < g:
            wynik += (g - lista[i])
            czy_poglebiono = True

    if czy_poglebiono == False:
        najm = min(lista)
        for i in range(len(lista)):
            if lista[i] == najm:
                wynik += (lista[i] -g)

    return wynik

print(krolik())



































