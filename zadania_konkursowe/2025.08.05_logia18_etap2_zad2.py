
def neon(lista):
    wynik = 0
    temp = 0

    for i in range(len(lista)-1):
        odl = 0
        for j in range(i + 1,len(lista)):
            odl += 1
            temp = lista[i] + lista[j] + odl * 2
            wynik = max(temp,wynik)

    return wynik


print(neon([1,10,1]))
print(neon([10, 4, 5, 7, 1, 4, 1]))

































