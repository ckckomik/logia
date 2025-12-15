from math import *

def ILEL(lista):
    zlicz = [0 for i in range(26)]
    lista = "".join(map(str,lista))
    wynik = []
    for i in lista:
        if i in "abcdefghijklmnopqrstuvwxyz":
            zlicz[ord(i) - 97] += 1
    idx = 0
    for i in zlicz:
        if i > 0:
            wynik.append([chr(idx + 97),i])
        idx += 1
    return wynik


print(ILEL(["alamakota"]))
print()
print(ILEL(["abrakadabra",[],[[ [],"hokus"],"pokus"]]))



































































