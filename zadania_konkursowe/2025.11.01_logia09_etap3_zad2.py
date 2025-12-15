from math import *

def dodawanie_gora(wiersze,licznik,slowo,idx):
    for i in range(licznik):
        if i == 0:
            wier = len(wiersze) - 1
        wiersze[wier].insert(0,slowo[idx])
        idx += 1
        wier -= 1
    return wiersze

def dodawanie_prawo(wiersze,licznik,slowo,idx):
    for i in range(licznik):
        if i == 0:
            wiersze.insert(0,[slowo[idx]])
        else:
            wiersze[0].append(slowo[idx])
        idx += 1
    return wiersze

def dodawanie_dol(wiersze,licznik,slowo,idx):
    for i in range(licznik):
        if i == 0:
            wier = 0
        wiersze[wier].append(slowo[idx])
        idx += 1
        wier += 1
    return wiersze

def dodawanie_lewo(wiersze,licznik,slowo,idx):
    for i in range(licznik):
        if i == 0:
            wiersze.append([slowo[idx]])
        else:
            wiersze[-1].insert(0,slowo[idx])
        idx += 1
    return wiersze

def SZYFR(słowa):
    slowa = słowa
    wynik = []

    for s in range(len(slowa)):
        slowo = slowa[s]
        wiersze = [[]]
        licznik = 1 #tyle chcemy 2 razy dodac poki mozna
        kierunek = "gora"
        ile_zost = len(slowo)
        idx = 0 # w slowie
        while ile_zost > 0:
            for i in range(2):
                if kierunek == "gora":
                    if ile_zost < licznik:
                        licznik = ile_zost
                    wiersze = dodawanie_gora(wiersze,licznik,slowo,idx)
                    idx += licznik
                    ile_zost -= licznik
                    kierunek = "prawo"
                    
                elif kierunek == "prawo":
                    if ile_zost < licznik:
                        licznik = ile_zost
                    wiersze = dodawanie_prawo(wiersze,licznik,slowo,idx)
                    idx += licznik
                    ile_zost -= licznik
                    kierunek = "dol"
                
                elif kierunek == "dol":
                    if ile_zost < licznik:
                        licznik = ile_zost
                    wiersze = dodawanie_dol(wiersze,licznik,slowo,idx)
                    idx += licznik
                    ile_zost -= licznik
                    kierunek = "lewo"

                else:
                    if ile_zost < licznik:
                        licznik = ile_zost
                    wiersze = dodawanie_lewo(wiersze,licznik,slowo,idx)
                    idx += licznik
                    ile_zost -= licznik
                    kierunek = "gora"

            licznik += 1
        haslo = ""
        for w in wiersze:
            haslo += "".join(map(str,w))
        wynik.append(haslo)
                
    print(wynik)



SZYFR(["abc","defg","hijkl"])
SZYFR(["konkurs","logia"])
SZYFR(["abcdefghijklmnopqrstuvwxy"])

































































