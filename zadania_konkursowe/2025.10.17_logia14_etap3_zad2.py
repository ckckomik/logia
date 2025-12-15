from math import *

def lewe_skr(n):
    skrajne = []
    for wiersz in range(1,n + 1):
        for e in range((wiersz-1)* n*n + 1, (wiersz-1)* n*n + 2 + n *2, n):
            skrajne.append(e)
    return skrajne

def przod_skr(n):
    skrajne = []
    for i in range(n):
        for j in range(n*n*i+1 , n*n*i + n + 1):
            skrajne.append(j)
    return skrajne

def tylne_skr(n):
    skrajne = []
    for wiersz in range(1,n + 1):
        for i in range(n*n*wiersz - n + 1,n*n*wiersz + 1):
            skrajne.append(i)
    return skrajne

def obok(n,k):
    wynik = []
    lewe = lewe_skr(n) #if not in
    przednie = przod_skr(n) #if not in
    tylne = tylne_skr(n) #if not in
    prawe = k % n == 0 # if false
    gorne = k - n*n > 0 #if true
    dolne = k + n*n <= n ** 3 #if true
    
    if k not in lewe:
        wynik.append(k-1)
    if k not in przednie:
        wynik.append(k - n)
    if k not in tylne:
        wynik.append(k + n)
    if prawe == False:
        wynik.append(k + 1)
    if gorne:
        wynik.append(k - n*n)
    if dolne:
        wynik.append(k + n*n)

    wynik = sorted(wynik)
    print(wynik)


obok(3,11)
obok(7,1)
obok(10,1000)








































