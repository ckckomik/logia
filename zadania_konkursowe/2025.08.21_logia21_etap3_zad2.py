from math import *

def lucas(n):
    a = 2
    b = 1

    if n < 3:
        if n == 1:
            print(a)
        if n == 2:
            print(b)
        return

    for i in range(n - 2):
        wynik = (a + b) % 100
        a = b
        b = wynik

    print(int(wynik))


##lucas(9)
##lucas(35)
##lucas(45)
##lucas(1)
##lucas(2)
lucas(10_000_000)
