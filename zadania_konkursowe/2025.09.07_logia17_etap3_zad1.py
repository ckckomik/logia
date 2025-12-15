from math import *

def litera(slowa):
    wynik = []
    zlicz = [0 for i in range(26)]
    indexy = []
    najw = 1

    for i in range(len(slowa)):
        slowo = slowa[i]
        for j in range(len(slowo)):
            zlicz[ord(slowo[j]) - 97] += 1

    maxi = max(zlicz)

    for i in range(26):
        if zlicz[i] == maxi:
            wynik.append(chr(i + 97))

    if len(wynik) == 1:
        print(*wynik)
    else:
        print(wynik)



litera(["ala","ma","kota"])
litera(["julka","lubi","psy"])
