
wynik = 0
wzrost = 4
lista = [1,2,3,4,8,1,1,3]
suma = 0
for i in range(len(lista)):
    if suma < wzrost:
        suma += lista[i]
    else:
        wynik += 1
        suma = lista[i]
        
if suma >= wzrost:
    wynik += 1

print(wynik)
















