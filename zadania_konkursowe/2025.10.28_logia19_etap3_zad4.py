from math import *

def pali(n):
    lista = []
    p = []
    for i in range(1,n + 1):
        if str(i) == str(i)[::-1]:
            p.append(i)
    dl = len(p)
    for a in range(dl):
        for b in range(a + 1,dl):
            if p[a] + p[b] >= n:
                break
            if str(n - p[a] - p[b]) == str(n - p[a] - p[b])[::-1] and p[a] != p[b] and p[a] != n-p[a]-p[b] and p[b] != n-p[a]-p[b] and sorted([p[a],p[b],n-p[a]-p[b]]) not in lista:
                lista.append(sorted([p[a],p[b],n-p[a]-p[b]]))
                break
    return len(lista)


print(pali(27))




























