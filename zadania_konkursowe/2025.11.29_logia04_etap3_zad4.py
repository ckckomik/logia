from math import *

def LKS(slowo):
    wynik = ""
    for znak in slowo:
        if znak in "0123456789":
            wynik += (znak + " ")
        else:
            wynik += ((ord(znak)-97 + 1) * "[" + (ord(znak)-97 + 1) * "]" + " ")
    return wynik


print(LKS("c3ba"))
print(LKS("a37ba"))
print(LKS("d"))



















