
def suma(idx,ile,lista):
    wyn = 0
    for i in range(idx, idx+ile):
        wyn += lista[i]
    return wyn

def okrag(n,lista):
    suma_listy = sum(lista)
    wynik = -1
    lista *= 2

    for i1 in range(1,n):
        for idx in range(n):
##            print(idx,i1,n-i1)
            s1 = suma(idx,i1,lista)
            s2 = suma_listy - s1
            if wynik == -1:
                wynik = abs(s1 - s2)
            else:
                wynik = min(wynik,abs(s1 - s2))

    return wynik


lista = [1,4,3,5,3,4]
lista = [1,7,9,9,3,4,5,7,4,1,3,3,4,5,1,5,4,1,3]*50
##lista = list(map(int,input().split()))
n = len(lista)
print(len(lista))
print(okrag(n,lista))
































