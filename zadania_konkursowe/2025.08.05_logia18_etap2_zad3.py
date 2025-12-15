
def ilerazy(n,lista):
    wynik = 0
    wartosc = 0
    prefi = [0] * (n+2)
    
    for i in range(0,len(lista)):
        if i == 0:
            prefi[i] += lista[i]
            continue
        if i % 2 == 0:
            prefi[i] += lista[i] + prefi[i-1]
        else:
            prefi[i] += prefi[i-1]
            prefi[i] -= lista[i]
            
    for i in range(len(lista)):
        if i%2 == 0:
            while wartosc < prefi[i]:
                if wartosc == n:
                    wynik += 1
                wartosc += 1
        else:
            while wartosc > prefi[i]:
                if wartosc == n:
                    wynik += 1
                wartosc -= 1
        
    return wynik


print(ilerazy(2, [3, 2]))
print(ilerazy(4, [5, 3, 5, 3, 2, 1]))





































