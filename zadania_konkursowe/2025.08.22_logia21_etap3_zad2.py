from math import *
from fractions import *
from decimal import Decimal,getcontext

def ulamek(litera):
    getcontext().prec = 50
    if ord(litera) <= ord("f"):
        nr_literki = ord(litera) - 96
        frac = Fraction(nr_literki,1)
        dec = Decimal(frac.numerator) / Decimal(frac.denominator)

    elif ord(litera) <= ord("k"):
        nr_literki = ord(litera) - 96 - 6
        frac = Fraction(nr_literki,2)
        dec = Decimal(frac.numerator) / Decimal(frac.denominator)

    elif ord(litera) <= ord("p"):
        nr_literki = ord(litera) - 96 - 11
        frac = Fraction(nr_literki,3)
        dec = Decimal(frac.numerator) / Decimal(frac.denominator)

    elif ord(litera) <= ord("u"):
        nr_literki = ord(litera) - 96 - 16
        frac = Fraction(nr_literki,4)
        dec = Decimal(frac.numerator) / Decimal(frac.denominator)

    else:
        nr_literki = ord(litera) - 96 - 21
        frac = Fraction(nr_literki,5)
        dec = Decimal(frac.numerator) / Decimal(frac.denominator)

    return dec

def trzyliterowe():
    getcontext().prec = 50
    licznik_wejscie,mianownik_wejscie = list(map(int,input().split()))
    wymaganie = Decimal(licznik_wejscie) / Decimal(mianownik_wejscie)
    wynik = []

    for a in range(26):
        for b in range(26):
            for c in range(26):
                litera_a = chr(97 + a)
                litera_b = chr(97 + b)
                litera_c = chr(97 + c)
                suma = ulamek(litera_a) + ulamek(litera_b) + ulamek(litera_c)
                if str(suma)[0:11] == str(wymaganie)[0:11] or float(suma) == float(wymaganie):
                    wynik.append(litera_a + litera_b + litera_c)
                    
    if wynik == []:
        return "BRAK"
    return wynik


print(trzyliterowe())


































