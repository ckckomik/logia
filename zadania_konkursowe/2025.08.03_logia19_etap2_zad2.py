
def liczby_lustrzane(liczba,n):
    wynik = -1
    
    for i in range(n):
        lustrzana = int(str(liczba)[::-1])
        suma = liczba + lustrzana
        if suma == int(str(suma)[::-1]):
            wynik = suma
            break
        liczba += lustrzana

    return wynik


print(liczby_lustrzane(91,1))




























