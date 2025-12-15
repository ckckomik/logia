from math import *

def roz(napis):
    wynik = ""
    dl = len(napis)
    if napis == napis[::-1]:
        return napis

    for lewy_sr in range(dl):
        if lewy_sr < dl-1:
            lewy = lewy_sr
            prawy_sr = lewy_sr + 1
            kandydat = []
            mozna = True

            while lewy >= 0 or prawy_sr < dl:
                if lewy >= 0 and prawy_sr < dl:
                    if napis[lewy] != napis[prawy_sr]:
                        mozna = False
                        break
                    kandydat.insert(0,napis[lewy])
                    kandydat.append(napis[prawy_sr])
                elif lewy >= 0:
                    kandydat.insert(0,napis[lewy])
                    kandydat.append(napis[lewy])
                else:
                    kandydat.insert(0,napis[prawy_sr])
                    kandydat.append(napis[prawy_sr])
                lewy -= 1
                prawy_sr += 1
            if mozna and (wynik == "" or len(kandydat) <= len(wynik)):
                if wynik == "":
                    wynik = kandydat
                else:
                    if len(kandydat) < len(wynik):
                        wynik = kandydat
                    else:
                        wynik = min(wynik,kandydat)

        kandydat = [napis[lewy_sr]]
        l = lewy_sr - 1
        p = lewy_sr + 1
        mozna = True
        while l >= 0 or p < dl:
            if l >= 0 and p < dl:
                if napis[l] != napis[p]:
                    mozna = False
                    break
                kandydat.append(napis[p])
                kandydat.insert(0,napis[l])
            elif l >= 0:
                kandydat.append(napis[l])
                kandydat.insert(0,napis[l])
            else:
                kandydat.append(napis[p])
                kandydat.insert(0,napis[p])
            p += 1
            l -= 1

        if mozna and (wynik == "" or len(kandydat) <= len(wynik)):
            if wynik == "":
                wynik = kandydat
            else:
                if len(kandydat) < len(wynik):
                        wynik = kandydat
                else:
                    wynik = min(wynik,kandydat)
        
    return "".join(map(str,wynik))



print(roz("ko"))
print(roz("abba"))
print(roz("abbaca"))











































