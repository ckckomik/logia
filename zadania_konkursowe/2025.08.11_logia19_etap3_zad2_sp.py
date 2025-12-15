from math import *

def dzien_roku(mies,dzien,czy):
    ktory = 0
    if czy == True:
        rok = [31,29,31,30,31,30,31,31,30,31,30,31]
    else:
        rok = [31,28,31,30,31,30,31,31,30,31,30,31]
    for i in range(mies - 1):
        ktory += rok[i]
    ktory += dzien
    return ktory

def tysiacznica(rok,mies,dzien):
    dni = 0
    for i in range(2):
        rok_przestepny = ((rok % 4 == 0) and (rok % 100 != 0)) or (rok % 400 == 0)
        if rok_przestepny:
            dni += 366
            if mies == 2 and dzien == 29:
                mies = 3
                dzien = 1
        else:
            dni += 365
        rok += 1

    print(dni)

    while dni < 1000:
        if rok_przestepny:
            czy = True
            ile_zost_roku = 366 - dzien_roku(mies,dzien,czy)
        else:
            czy = False
            print(mies,dzien,czy)
            ile_zost_roku = 365 - dzien_roku(mies,dzien,czy)

        if ile_zost_roku <= (1000 - dni):
            dni += ile_zost_roku
            rok += 1
        else:
            dni += (1000 - dni)
        
##        break

    return dni,rok



def urodziny(uddmmrrrr,ile):
    rok = int(uddmmrrrr[5:9])
    mies = int(uddmmrrrr[3:5])
    dzien = int(uddmmrrrr[1:3])

    print(tysiacznica(2004,2,29))
    print(tysiacznica(rok,mies,dzien))




urodziny("u13022004",2)




























