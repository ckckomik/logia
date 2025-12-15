from math import *
import time

def czy_pierwsza(od,do):
    liczby_pierwsze = []
    for i in range((od//2)*2+1,do+1,2):
        czy_zwykla = False
        for j in range(2,i):
            if i%j == 0:
                czy_zwykla = True
                break
            
        if czy_zwykla == False:
            liczby_pierwsze.append(i)
    if od == 2:
        liczby_pierwsze.append(2)
        
    return liczby_pierwsze

def liczby_Germain():
    a,b = list(map(int,input().split()))
    wynik = 0
    liczby_pierwsze = czy_pierwsza(a,b)
    for i in liczby_pierwsze:
        liczba = i * 2 +1
        if len(czy_pierwsza(liczba,liczba+1)) > 0:
            wynik +=1
    return wynik  

print(liczby_Germain())































