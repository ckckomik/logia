def dzien_roku():
    miesiac,dzien = list(map(int,input().split()))
    rok = [11,13,11,13,11,13,13,11,13,11,13,11]
    wynik = 0
    for i in range(miesiac -1):
        wynik += rok[i]

    wynik += dzien
    return wynik

print(dzien_roku())
    



























