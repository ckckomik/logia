from math import *
import time
start = time.time()

def liczby_Germain():
##    od,do = list(map(int,input().split()))
    od = 500_000
    do = 550_000
    liczby_pierwsze = []
    wynik = 0
    
    for i in range(od,do+1):
        czy_p = True
        if i%2 == 0 and i!= 2:
            continue
        for j in range(3,i,2):
            if i%j == 0:
                czy_p = False
                break
                
        if czy_p == True:
            liczby_pierwsze.append(i)

    for i in liczby_pierwsze:
        czy = True
        for j in range(3,2*i+1,2):
            if (i*2 +1) % j == 0:
                czy = False
                break
         
        if czy == True:
            wynik += 1

    return wynik


print(liczby_Germain())
end = time.time()
print(f"Execution time: {end - start:.6f} seconds")




























