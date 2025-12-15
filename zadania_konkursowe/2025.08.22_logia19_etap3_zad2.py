from calendar import *
from datetime import *

def urodziny(wejscie,n):
    dzien = wejscie[1:3]
    mies = wejscie[3:5]
    rok = wejscie[5:10]
    data = date(int(rok), int(mies), int(dzien))
    
    for i in range(n):
        wynik = ""
        wynik = data + timedelta(days = 1000)
        data = wynik

    dzien_wynik = str(wynik)[0:4]
    mies_wynik = str(wynik)[5:7]
    rok_wynik = str(wynik)[8:10]
    print("\"u" + rok_wynik + mies_wynik + dzien_wynik + "\"")


urodziny("u13022004",2)
urodziny("u15011905",10)





































