
def kwiatki():
    n = int(input())
    lista = list(map(int,input().split()))
    wynik = 0

    if n < 3:
        return max(lista)

    for i in range(2,n):
        lista[i] += max(lista[0 : i - 1])
        wynik = max(wynik,lista[i])

    return wynik


print(kwiatki())






























