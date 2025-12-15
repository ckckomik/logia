
def budowanie(dl,kandydat,napis,lewy,prawy):
    while lewy > -1 or prawy < dl:
        if lewy > -1 and prawy < dl:
            if napis[lewy] == napis[prawy]:
                kandydat.insert(0,napis[lewy])
                kandydat.append(napis[prawy])
            else:
                return False
        elif lewy > -1 and prawy >= dl:
            kandydat.insert(0,napis[lewy])
            kandydat.append(napis[lewy])
        elif lewy <= -1 and prawy < dl:
            kandydat.insert(0,napis[prawy])
            kandydat.append(napis[prawy])
        lewy -= 1
        prawy += 1
    return "".join(map(str,kandydat))

def roz(napis):
    dl = len(napis)
    wynik = "z" * 1500000
    najkr_dotychczas = 100_000_000
    if napis == napis[::-1]:
        return napis

    for srodeczek in range(dl):
        #dla parzystego palindromu
        if srodeczek + 1 < dl and napis[srodeczek] == napis[srodeczek + 1]:
            para = srodeczek + 1
            kandydat = [napis[srodeczek],napis[para]]
            budowa = budowanie(dl,kandydat,napis,srodeczek-1,para+1)
            if budowa != False:
                if len(budowa) < najkr_dotychczas:
                    wynik = budowa
                    najkr_dotychczas = len(budowa)
                elif len(budowa) == najkr_dotychczas:
                    wynik = sorted([budowa,wynik])[0]
        #dla nieparzystego
        kandydat = [napis[srodeczek]]
        budowa = budowanie(dl,kandydat,napis,srodeczek-1,srodeczek+1)
        if budowa != False:
            if len(budowa) < najkr_dotychczas:
                najkr_dotychczas = len(budowa)
                wynik = budowa
            elif len(budowa) == najkr_dotychczas:
                wynik = sorted([budowa,wynik])[0]

    return wynik



print(roz("ko"))
print(roz("abba"))
print(roz("abbaca"))
































