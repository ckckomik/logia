
def Beauforta():
    wiadomosc, klucz = input().split()
    dl_wiadomosci = len(wiadomosc)
    klucz *= dl_wiadomosci
    wynik = ""
    alfabet = []

    for i in range(26):
        alfabet.append(chr(i + 97))

    niezwykly_alfabet = alfabet * 5

    for i in range(dl_wiadomosci):
        litera = wiadomosc[i]
        if ord(litera) - 97 <= ord("m"):
            symetryczna = alfabet[- (ord(litera) - 97) - 1]
        else:
            symetryczna = alfabet[- ord(litera) - 97 - 1]
            
        przesuniecie = ord(klucz[i]) - 97 + 1
        wynik += niezwykly_alfabet[(ord(symetryczna) - 97 + przesuniecie)]

    return wynik


print(Beauforta())




























