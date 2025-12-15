from math import *

def liczba(a,n):
    lewy_koniec = 1
    prawy_koniec = a

    while lewy_koniec <= prawy_koniec:
        srednia = (lewy_koniec + prawy_koniec) // 2
        if srednia ** n == a:
            return srednia
        if srednia ** n < a:
            kandydat = srednia
            lewy_koniec = srednia + 1
        if srednia ** n > a:
            prawy_koniec = srednia - 1
    return kandydat


print(liczba(1024,2))
print(liczba(899,2))
print(liczba(11000,3))
print(liczba(90972061672647417382949994702882855264900000,2))







