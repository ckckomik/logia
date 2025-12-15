
def szyfruj(tekst_jawny,slowo):
    wynik = [""] * len(tekst_jawny)
    alfabet = []
    
    for i in range(26):
        alfabet.append(chr(i + 97))

    lista_slowa = list(slowo)
    lista_slowa.extend(alfabet)
    slownik = dict.fromkeys(lista_slowa)
    lista_slowa = list(slownik)

    for i in range(len(tekst_jawny)):
        slowo = tekst_jawny[i]
        for j in range(len(tekst_jawny[i])):
            wynik[i] += lista_slowa[ord(slowo[j]) - 97]

    print(wynik)


szyfruj(["prawie", "tajne"], "okno")
szyfruj(["drugi", "komunikat", "bardzo", "tajny"], "kajak") 









































