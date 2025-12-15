from math import *

def wspinaczka():
    w,k = list(map(int,input().split()))
    wiersze = []
    for i in range(w):
        wiersze.append(list(map(int,input().split())))

    maxi_pola = [[0 for i in range(k)]for i in range(w)]

    for i in range(w):
        for j in range(k):
            maxi_pola[i][j] = wiersze[i][j]

    for wier in range(w - 1):
        for kol in range(k):
            maxi_pola[wier+1][kol] = max(maxi_pola[wier+1][kol],wiersze[wier+1][kol]+maxi_pola[wier][kol])
            if kol == 0:
                maxi_pola[wier + 1][-1] = max(maxi_pola[wier+1][-1], wiersze[wier + 1][-1]+ maxi_pola[wier][kol])
                maxi_pola[wier + 1][1] = max(maxi_pola[wier+1][1], wiersze[wier + 1][1]+ maxi_pola[wier][kol])
            elif kol == k-1:
                maxi_pola[wier + 1][-2] = max(maxi_pola[wier+1][-2], wiersze[wier + 1][-2]+ maxi_pola[wier][kol])
                maxi_pola[wier + 1][0] = max(maxi_pola[wier+1][0], wiersze[wier + 1][0]+ maxi_pola[wier][kol])
            else:
                maxi_pola[wier + 1][kol-1] = max(maxi_pola[wier+1][kol-1], wiersze[wier+1][kol-1]+ maxi_pola[wier][kol])
                maxi_pola[wier + 1][kol+1] = max(maxi_pola[wier+1][kol+1], wiersze[wier+1][kol+1]+ maxi_pola[wier][kol])

    print(max(maxi_pola[-1]))



wspinaczka()











