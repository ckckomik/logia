from math import *

def gora(wiersze,slowo,ile,idx):
    for i in range(ile):
        wiersze[-1 - i].insert(0,slowo[idx])
        idx += 1
    return wiersze

def prawo(wiersze,slowo,ile,idx):
    for i in range(ile):
        if i == 0:
            wiersze.insert(0,[slowo[idx]])
        else:
            wiersze[0].append(slowo[idx])
        idx += 1
    return wiersze

def dol(wiersze,slowo,ile,idx):
    for i in range(ile):
        wiersze[i].append(slowo[idx])
        idx += 1
    return wiersze

def lewo(wiersze,slowo,ile,idx):
    for i in range(ile):
        if i == 0:
            wiersze.append([slowo[idx]])
        else:
            wiersze[-1].insert(0,slowo[idx])
        idx += 1
    return wiersze

def SZYFR(słowa):
    wyniki = []
    slowa = słowa

    for s in range(len(slowa)):
        slowo = slowa[s]
        wiersze = [[]]
        idx = 0
        liczba = 1
        ile_zost = len(slowo)
        kierunek = "gora"
        
        while ile_zost > 0:
            for i in range(2):
                ile = min(ile_zost,liczba)
                
                if kierunek == "gora":
                    wiersze = gora(wiersze,slowo,ile,idx)
                    kierunek = "prawo"
                    
                elif kierunek == "prawo":
                    wiersze = prawo(wiersze,slowo,ile,idx)
                    kierunek = "dol"
                    
                elif kierunek == "dol":
                    wiersze = dol(wiersze,slowo,ile,idx)
                    kierunek = "lewo"
                    
                else:
                    wiersze = lewo(wiersze,slowo,ile,idx)
                    kierunek = "gora"
                    
                idx += ile
                ile_zost -= ile
            liczba += 1

        haslo = [i for wiersz in wiersze for i in wiersz]
        wyniki.append("".join(map(str,haslo)))
        
    print(wyniki)


SZYFR(["abc","defg","hijkl"])
SZYFR(["konkurs","logia"])





























