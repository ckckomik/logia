
def stworzona_kolumna(idx):
    kol = []
    for j in range(idx,idx + 26):
        if j > 25:
            kol.append(chr(j + 65 - 26))
        else:
            kol.append(chr(j + 65))
    return kol

def deszyfr(szyfrogram,klucz):
    klucz *= len(szyfrogram)
    wynik = ""
    kolumny = [] 

    for i in range(26):
        kolumny.append(stworzona_kolumna(i))
    
    for i in range(len(szyfrogram)):
        kolumna = kolumny[ord(klucz[i]) - 65]
        idx = kolumna.index(szyfrogram[i])
        wynik += kolumny[0][idx]

    print(wynik)
    

deszyfr("ZZGUAVCZI","LOGIA")


































