from math import *
import copy

def POLE(n,ruchy):
    wiersz = [0 for i in range(n*2 - 1)]
    wiersze = [copy.copy(wiersz) for i in range(n*2-1)]
    akt_w = ruchy[0][1]
    akt_k = ruchy[0][0]
    ruch = 1
    wiersze[akt_w-1][akt_k-1] += 1

    while ruch < len(ruchy):
        if akt_w < ruchy[ruch][1]:
            akt_w += 1
        if akt_k < ruchy[ruch][0]:
            akt_k += 1
        if akt_w > ruchy[ruch][1]:
            akt_w -= 1
        if akt_k > ruchy[ruch][0]:
            akt_k -= 1
        wiersze[akt_w-1][akt_k-1] += 1
        if wiersze[akt_w-1][akt_k-1] == 2:
            return [akt_k,akt_w]
        if akt_k == ruchy[ruch][0] and akt_w == ruchy[ruch][1]:
            ruch += 1
    return 0


print(POLE(4,[[4,7],[5,6],[5,4],[7,2]]))
print(POLE(6,[[2,3],[5,6],[5,4],[1,4]]))
print("Własne:")
print(POLE(6,[[2,3],[5,6],[1,2]]))























