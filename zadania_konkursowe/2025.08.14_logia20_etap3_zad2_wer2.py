from math import *
import time

start_time = time.time()

def lucas(n):
    a = 2
    b = 1
    c = a + b
    licznik = 3

    if n == 1:
        return 2
    elif n == 2:
        return 1

    for i in range(n - 2):
        if licznik == 3:
            c = (a + b) % 100
            licznik = 4
            continue
        if licznik == 4:
            a = (b + c) % 100
            licznik = 5
            continue
            
        if licznik == 5:
            b = (a + c) % 100
            licznik = 3
            continue

    if licznik == 4:
       return c 
    if licznik == 5:
       return a 
    if licznik == 3:
       return b

    
##print(lucas(9))
##print(lucas(35)) 
##print(lucas(45))
##print()
##print(lucas(1)) # moje
##print(lucas(2))
##print(lucas(3))
print(lucas(10_000_000))
end_time = time.time()
print(f"Execution time: {end_time - start_time:.6f} seconds")






















