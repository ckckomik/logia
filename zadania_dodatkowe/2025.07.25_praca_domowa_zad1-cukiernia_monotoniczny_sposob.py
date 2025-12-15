def stos_monotoniczny(kolejka):
    lista = []
    idxy = []
    wynik = 0

    for i in range(len(kolejka)):
        czy_zmienil = False
        
        for j in range(len(lista)):
            if kolejka[i] < lista[j]:
                lista[j] = kolejka[i]
                idxy[j] = i
                czy_zmienil = True
                break

        if czy_zmienil == False:
            lista.append(kolejka[i])
            idxy.append(i)

    ost_przystanek = 0
    
    for i in range(len(lista)):
        wynik += ((idxy[i] - ost_przystanek) * lista[i])
        ost_przystanek = idxy[i]

    wynik += 1
    return wynik

n = int(input())
kolejka = list(map(int,input().split()))
print(stos_monotoniczny(kolejka))

##1 2 3 8

































