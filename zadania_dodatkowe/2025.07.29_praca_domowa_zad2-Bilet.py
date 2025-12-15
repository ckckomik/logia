def bilet(lista):
    prefiks = 0
    maxi = 0
    
    for i in range(2):
        for j in range(len(lista)):
            prefiks += lista[j]
            maxi = max(maxi,prefiks)
        if maxi == 0:
            break

    return maxi

n = int(input())
lista = list(map(int,input().split()))
print(bilet(lista))


































