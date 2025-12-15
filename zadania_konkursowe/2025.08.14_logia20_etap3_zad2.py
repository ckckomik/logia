from math import *
##import sys
import time

start_time = time.time()

def lucas(n):
    a = 2
    b = 1
    c = a + b
##    sys.set_int_max_str_digits(10 ** 7)
    licznik = 3

    if n == 1:
        return 2
    elif n == 2:
        return 1

    for i in range(n - 2):
        if licznik == 3:
            c = a + b
            licznik = 4
            continue
        if licznik == 4:
            a = b + c
            licznik = 5
            continue
            
        if licznik == 5:
            b = a + c
            licznik = 3
            continue

    if licznik == 4:
       return c % 100
    if licznik == 5:
       return a % 100
    if licznik == 3:
       return b % 100

    
print(lucas(9))
print(lucas(35)) 
print(lucas(45))
##print()
##print(lucas(1)) # moje
##print(lucas(2))
##print(lucas(3))
print(lucas(5_000_000))
end_time = time.time()
print(f"Execution time: {end_time - start_time:.6f} seconds")






















