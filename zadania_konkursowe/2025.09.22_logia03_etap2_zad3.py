from math import *

def PUNKTY(lp):
    wynik = "fałsz"
    dl = len(lp)

    for i in range(dl):
        for j in range(i+1,dl):
            if lp[i][0] == lp[j][0] or lp[i][1] == lp[j][1]:
                wynik = "prawda"
                break
    return wynik


print(PUNKTY([[22,33],[33,22],[66,77]]))
print(PUNKTY ([[11,22],[33,44],[11,55]]))

























