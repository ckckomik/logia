from math import *
import time
start = time.time()

def czy_p(liczba):
    wyjscie = True
    for i in range(2,liczba):
        if liczba%i == 0:
            wyjscie = False
            break
        
    return wyjscie

def nast(idx,liczby): 
    for i in range(idx +1,len(liczby)):
        if liczby[i][1]:
            return i
    return -1

def sito(do,liczby):
    for i in range(0,len(liczby)):
        if liczby[i][1] == False:
            continue
        for j in range(i+liczby[i][0],len(liczby),liczby[i][0]):
            liczby[j][1] = False
            
    return liczby

def liczby_Germain():
##    od,do = list(map(int,input().split()))
    od = 500_000
    do = 550_000

##    od = 10
##    do = 1000
    liczby = [[0,True] for i in range(do)]
    wynik = 0
    pierwsze = []
##    print(liczby)

    for i in range(2,do+1):
##        liczby.append([i,True])
        liczby[i-2][0] = i

##    print(liczby)
    liczby = sito(do,liczby)
##    print(liczby)
    for i in range(od-2,len(liczby)):
        if liczby[i][1] and czy_p(liczby[i][0] * 2+1):
            wynik += 1

    return wynik
    

print(liczby_Germain())
end = time.time()
print(f"Execution time: {end - start:.6f} seconds")




























