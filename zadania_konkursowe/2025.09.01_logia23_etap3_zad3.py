from math import *

def cyfrowanie(litery):
    if len(litery) == 1:
        return ord(litery) - 65
    ord1 = ord(litery[0])
    ord2 = ord(litery[1])
    for i in range(26):
        for j in range(26):
            if i + 65 == ord1 and j + 65 == ord2:
                return 26 + i * 26 + j

def arkusz( wejscie = []):
    wynik = 0
    
    zakresy = [[]for i in range(len(wejscie))]
    kolumny = [chr(i + 65) for i in range(26)]
    for i in range(26):
        for j in range(26):
            kolumny.append(chr(i + 65) + chr(j + 65))
    wiersze = [[0 for i in range(702)]for i in range(500)]
    poczatki = []
    konce = []

    for i in range(len(wejscie)):
        czy = False
        znaki1 = ""
        znaki2 = ""
        w1 = ""
        w2 = ""
        for j in wejscie[i]:
            if j == ":":
                czy = True
            if ord(j) >= ord("A") and ord(j) <= ord("Z"):
                if czy: #do (koniec zakr)
                    znaki2 += j
                else:
                    znaki1 += j
            elif j in "1234567890":
                if czy:
                    w2 += j
                else:
                    w1 += j
        cyfry1 = cyfrowanie(znaki1)
        cyfry2 = cyfrowanie(znaki2)
        w1 = int(w1) - 1
        w2 = int(w2) - 1
        poczatki.append([w1,cyfry1])
        konce.append([w2,cyfry2])

    for i in range(len(wejscie)):
        wiersz1 = poczatki[i][0]
        wiersz2 = konce[i][0]
        for w in range(min(wiersz1,wiersz2),max(wiersz1,wiersz2) + 1):
            kol1 = poczatki[i][1]
            kol2 = konce[i][1]
            for k in range(min(kol1,kol2),max(kol1,kol2) + 1):
                wiersze[w][k] = 1
    for i in range(500):
        for j in range(702):
            wynik += wiersze[i][j]

    print(wynik)


##wejscie = ["A1:C2","A2:F2","B2:F4","E1:F4"]
##arkusz(wejscie)
##wejscie = ["Z2:AA10", "Y6:AB12"]
##arkusz(wejscie)
##wejscie = ["B2:XF4", "A1:D3"]
##arkusz(wejscie)

wejscie = ["A1:ZZ500","A1:ZZ500","A1:ZZ500","A1:ZZ500","A1:ZZ500","A1:ZZ500",
           "A1:ZZ500","A1:ZZ500","A1:ZZ500","A1:ZZ500","A1:ZZ500","A1:ZZ500",
           "A1:ZZ500","A1:ZZ500","A1:ZZ500","A1:ZZ500","A1:ZZ500","A1:ZZ500",
           "A1:ZZ500","A1:ZZ500",]
arkusz(wejscie)





##    


































