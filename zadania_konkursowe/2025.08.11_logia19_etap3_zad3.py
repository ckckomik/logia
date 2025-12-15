from math import *

def okres(dzielnik):
    wynik = 0
    dotychczasowe = []
    dzielna = 10
    
    while dzielna not in dotychczasowe:
        while dzielna // dzielnik < 1:
            dotychczasowe.append(dzielna)
            dzielna *= 10
            
        if dzielna in dotychczasowe:
            break
        dotychczasowe.append(dzielna)
        dzielna = (dzielna % dzielnik) * 10
        if dzielna == 0:
            return 0

    wynik = len(dotychczasowe) - dotychczasowe.index(dzielna)
    return wynik
        

print(okres(6))   # 1
print(okres(7))   # 6
print(okres(250)) # 0
print(okres(3))   # 1
print(okres(33))  # 2
print("koniec")




















