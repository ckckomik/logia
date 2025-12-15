from math import *

def komunikacja():
    n,m = list(map(int,input().split()))
    trasy = []
    for i in range(m):
        trasy.append(list(map(int,input().split())))
    start,cel = list(map(int,input().split()))
    sasiedzi = [[]for i in range(n+1)]
    for t in range(m):
        for p in range(len(trasy[t]) - 1):
            p1 = trasy[t][p]
            p2 = trasy[t][p+1]
            sasiedzi[p1].append(p2)
            sasiedzi[p2].append(p1)
    ile_min = [-1 for i in range(n+1)]
    ile_min[start] = 0
    idx = 0
    kolejka = [start]
    while idx < len(kolejka):
        teraz = kolejka[idx]
        if teraz == cel:
            break
        for przystanek in sasiedzi[teraz]:
            if ile_min[przystanek] == -1:
                ile_min[przystanek] = ile_min[teraz] + 1
                kolejka.append(przystanek)
        idx += 1
    print(ile_min[cel])


komunikacja()








































