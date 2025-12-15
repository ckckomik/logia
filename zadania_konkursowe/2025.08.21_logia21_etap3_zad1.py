
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE
# ROZWIAZANIE NIE DZIALA - TO CO JEST PONIZEJ TO CZESCIOWE ROZW, ALE SLABE I NIE JEST PELNE


from math import *

def symetryczna(liczba):
    liczba = list(str(liczba))
    for i in range(len(liczba)):
        if liczba[i] == "7":
            liczba[i] = "1"
        elif liczba[i] in ["4","9"]:
            liczba[i] = "2"
        elif liczba[i] in "68":
            liczba[i] = "3"

    if liczba == liczba[::-1]:
        return True
    return False

def naszyjnik():
##    korale = 237
##    korale = 79998
    korale = 72299
##    korale = 1998
##    korale = 7719668571
    og = korale
    wynik = list(str(korale))
    temp = korale

    if symetryczna(korale):
        return korale

    #jest nie symetryczna
    licznik = 0
    while symetryczna(korale) == False:
        temp = int(temp) + 1
        pierwsza = str(temp)[0]
        ostatnia = str(temp)[-1]
##        print(pierwsza,ostatnia)
        if symetryczna(int(pierwsza + ostatnia)):
            wynik[0 + licznik] = pierwsza
            wynik[-1 - licznik] = ostatnia
            print(pierwsza + ostatnia, temp)
            temp = str(temp)[1 : -1]
            if symetryczna(temp):
                break
            print("M",temp)
            licznik += 1

    print(":)",temp,wynik)
    roznica = int("".join(map(str,wynik))) - og 
    print("akuku",roznica,len(str(roznica)))

    for i in range(- len(str(roznica)) + 1, 0, 1):
        print("abc",i)
        if wynik[i] == "7":
            wynik[i] = "1"
        elif wynik[i] in ["4","9"]:
            wynik[i] = "2"
        elif wynik[i] in "68":
            wynik[i] = "3"

    print(wynik)
    





print(naszyjnik())
































