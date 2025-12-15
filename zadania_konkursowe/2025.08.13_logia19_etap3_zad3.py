
def ile(lista):
    wynik = 0
    wiedza = []
    n = len(lista)

    for i in range(n):
        idx = i
        while lista[idx] not in wiedza:
            wiedza.append(lista[idx])
            idx = lista[idx] - 1
            if (len(wiedza) == n) or (lista[idx] in wiedza):
                wynik += 1
                break
            
        if (len(wiedza) == n):
            break

    return wynik


print(ile([2, 4, 5, 1, 3]))
print(ile([7,6,4,3,1,2,5]))

print(ile([3,2,4,5,1,6,7])) # moje
print(ile([3,2,4,5,7,6,1])) 












