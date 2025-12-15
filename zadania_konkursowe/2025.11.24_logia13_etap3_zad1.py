from math import *

def KULKI(s):
    zielone = s.count("z")
    czerwone = s.count("c")
    wynik = 0
    poprawny = ""
    for i in range(len(s)):
        if czerwone > 0:
            poprawny += "c"
            czerwone -= 1
        if zielone > 0:
            poprawny += "z"
            zielone -= 1
    for i in range(len(s)):
        if poprawny[i] != s[i]:
            wynik += 1
    if wynik % 2 == 1:
        return wynik // 2 + 1
    return wynik // 2


print(KULKI("czczczzz"))
print(KULKI("czczzczz"))
print("Własne:")
print(KULKI("c"))
print(KULKI("ccczz"))
print(KULKI("ccczzz"))
print(KULKI("cccczzzz"))
print(KULKI("czzzzczcc"))














