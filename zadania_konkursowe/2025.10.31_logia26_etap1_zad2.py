from math import *

def karmniki():
    n = 0
    k,m,c = list(map(int,input().split()))
    koszt = k
    zwrot = 0
    udalo_sie = False

    while n <= 2000:
        n += 1
        koszt += m
        zwrot += c
        if zwrot > koszt:
            udalo_sie = True
            break

    if udalo_sie:
        print(n)
        return
    print(-1)


karmniki()















