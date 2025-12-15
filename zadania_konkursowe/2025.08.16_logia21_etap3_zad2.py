from fractions import *
import time

def trzyliterowe():
    licznik_w ,mianownik_w = list(map(int,input().split()))
    wymaganie = Fraction(licznik_w , mianownik_w)
    slownik = dict()
    wynik = []
    
    combos = []
    
    zliczanie = 1
    for i in range(97,97+6):
        slownik[chr(i)] = i + 1 - 97

    zliczanie += 1
    for i in range(1,6):
        slownik[chr(i + 97 + 5)] = Fraction(i/zliczanie)

    zliczanie += 1
    for i in range(1,6):
        slownik[chr(i + 97 + 10)] = Fraction(i/zliczanie)

    zliczanie += 1
    for i in range(1,6):
        slownik[chr(i + 97 + 15)] = Fraction(i/zliczanie)

    zliczanie += 1
    for i in range(1,6):
        slownik[chr(i + 97 + 20)] = Fraction(i/zliczanie)

    for a in range(97,97 + 26):
        for b in range(97,97 + 26):
            for c in range(97,97 + 26):
                combos.append([chr(a) + chr(b) + chr(c), slownik[chr(a)] + slownik[chr(b)] + slownik[chr(c)]])

    for i in combos:
        if abs(i[1] - wymaganie) < Fraction(1,100_000_000_000_000):
            wynik.append(i[0])
    if len(wynik) == 0:
        print("BRAK")
    else:
        print(*wynik)           


##start_time = time.time()
trzyliterowe()
##end_time = time.time()
##print(f"Execution time: {end_time - start_time:.6f} seconds")



