from math import *

def szyfrowanie(slowo):
    licznik = 0
    wynik = ""
    samogloski = ""
    wspolgloski = ""

    for i in slowo:
        if i=="a" or i=="e" or i=="i" or i=="o" or i=="u" or i=="y":
            samogloski += i
        else:
            wspolgloski +=i

    slowo = samogloski + wspolgloski

    for i in range(1,len(slowo)):
        
        if slowo[i] == slowo[i-1]:
            licznik += 1
            if i == 1:
                licznik +=1
            elif slowo[i-2] != slowo[i-1]:
                licznik +=1
            if i == len(slowo)-1:
                wynik += slowo[i]
                wynik += str(licznik)
                
        else:
            if licznik > 0:
                wynik += slowo[i-1]
                wynik += str(licznik)
                licznik = 0

            if i < len(slowo)-1 and slowo[i+1] != slowo[i] or i == len(slowo)-1:
                if i == 1:
                    wynik += slowo[i-1]
                    
                wynik += slowo[i]

    return wynik

def kodowanie():
    n = int(input())
    hasla = []
    
    for i in range(n):
        hasla.append(input().split())
        
    for i in range(n):
        hasla[i][0] = sorted(hasla[i][0])

    for a in range(n):
        slowo = hasla[a][0]
        
        if len(slowo) == 1:
            print(slowo[0])
        else:
            print(szyfrowanie(slowo))


kodowanie()

































