from math import *
import time

start_time = time.time()

def liczby_Janka():
    wynik = []
    wczytana = 10_000_000
##    wczytana = 40
##    wczytana = 302
##    wczytana = 1200

##    wczytana = int(input())
    liczba = wczytana + 1 
    znalezione = 0
    m = 0

    while znalezione < 5 or m == 100: 
        suma = 0
        ile = 0
        for i in range(1,int(liczba/2 +1)):
            if liczba % i == 0:
                suma += i
                ile += 1
        if ile > 1:
            srednia = suma / ile
            pierwiastek = sqrt(liczba)
            if srednia < pierwiastek:
                wynik.append(liczba)
                znalezione += 1
        liczba += 1
        m += 1

    return wynik  
        

print(*liczby_Janka())


end_time = time.time()
print(f"Execution time: {end_time - start_time:.6f} seconds")




























