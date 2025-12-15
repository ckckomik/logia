from math import *

def konferencja():
    wynik = 0
    wejscie = ["11:55","12:15","12:00","12:15","13:00"]
##    wejscie = ["10:45","11:00"]
##    wejscie = ["11:45","12:00"]
    wejscie = ["11:45"]
    n = len(wejscie)
    godziny = []
        
    wejscie = sorted(wejscie)

    for i in wejscie:
        start = 60 * int(i[0:2]) +  int(i[3:5])
        stop = start + 15 
        if int(i[0:2]) % 2 != 0:
            stop += 10 
        godziny.append([start,stop,[1]])

    temp = [0] * n
    
    for i in range(n - 1):
        koniec = godziny[i][1]
        for j in range(i + 1, n):
            if godziny[j][0] >= koniec:
                godziny[j][2].append(max(godziny[i][2]) + 1)
                break

    for i in godziny:
        wynik = max(max(i[2]),wynik)

    print(wynik)



konferencja()





































