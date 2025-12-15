from datetime import *

def urodziny(data,n):
    rok = int(data[5:9])
    mies = int(data[3:5])
    dzien = int(data[1:3])

    wynik = (date(rok,mies,dzien) + timedelta(days = 1000 * n))
    print("u" + str(wynik)[8:10] + str(wynik)[5:7] + str(wynik)[0:4])
    

urodziny("u13022004",2)


