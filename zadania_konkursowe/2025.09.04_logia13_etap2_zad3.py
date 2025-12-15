
def PASCAL(w,p):
    liczba_w = w + 1
    wiersze = [[]for i in range(liczba_w)]
    wiersze[0].append(1)
    
    for i in range(1,liczba_w):
        for j in range(i + 1):
            if j == 0 or j == i:
                wiersze[i].append(1)
            else:
                przed_po = wiersze[i - 1][j]
                przed_przed = wiersze[i - 1][j - 1]
                wiersze[i].append(przed_po + przed_przed)

    print(wiersze[w - 1][p - 1])
    

PASCAL(5,3)
PASCAL(10,7)

PASCAL(1,1) #moje
PASCAL(2000,5)
