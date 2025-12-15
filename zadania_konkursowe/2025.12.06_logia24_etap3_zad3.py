from math import *

def komunikacja():
    n,m = list(map(int,input().split()))
    trasy = []
    for i in range(m):
        trasy.append(list(map(int,input().split())))
    start,cel = list(map(int,input().split()))
    sasiedzi = [[]for i in range(n+1)]
    for t in trasy:
        for i in range(len(t) - 1):
            sasiedzi[t[i]].append(t[i+1])
            sasiedzi[t[i+1]].append(t[i])
    min_koszt = [-1 for i in range(n+1)]
    odwiedzic = [start]
    min_koszt[start] = 0
    while len(odwiedzic) != 0:
        teraz = odwiedzic[0]
        odwiedzic.pop(0)
        if teraz == cel:
            break
        for s in sasiedzi[teraz]:
            if min_koszt[s] == -1:
                min_koszt[s] = min_koszt[teraz] + 1
                odwiedzic.append(s)
    print(min_koszt[cel])


komunikacja()
















