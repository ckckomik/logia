
def dywan():
    bok_dywanu = int(input())
    wejscie = "ZZZZPPPZZZZZZPPPPPZZZZPPPPPPPZZZZPPPPPZZZZZZPPPZZZ"
##    wejscie = "ZZZPZPPZPZPPPZPPPPPPZPPZPPPPPZ"
##    wejscie = "ZPZPZPZPZPZPPPZPZPZPZPZPZ"
    dywan = input()
    wynik = 0
    dl_wejscia = len(wejscie)
    idx = 0
    wiersze = [[]for i in range(dl_wejscia // bok_dywanu)]

    for i in range(1,dl_wejscia + 1):
        wiersze[idx].append(wejscie[i - 1])
        if i % bok_dywanu == 0:
            idx += 1

    for ktory in range(1,dl_wejscia // bok_dywanu - 1):
        wiersz = wiersze[ktory]
        for litera in range(1,bok_dywanu - 1,):
            if wiersz[litera] == "P" and wiersze[ktory - 1][litera] == "P":
                if wiersze[ktory + 1][litera] == "P":
                    if wiersze[ktory][litera - 1] == "P":
                        if wiersze[ktory][litera + 1] == "P":
                            wynik += 1

    return wynik
    

print(dywan())

























