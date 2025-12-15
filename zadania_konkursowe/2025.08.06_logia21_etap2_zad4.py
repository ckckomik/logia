
def liczby_czterocyfrowe():
    liczba = int(input())
##    liczba = 2500
    roznica = liczba
    wynik = 0
    
    while wynik < 1000 or roznica < 1000:
        liczba = roznica
        lista_najm = sorted(list(str(liczba)))
        lista_najw = sorted(list(str(liczba)),reverse=True)
        najw = ""
        najm = ""
        if len(lista_najw) < 4:
            break
        for i in range(4):
            najw += lista_najw[i]
            najm += lista_najm[i]
        najm = int(najm)
        najw = int(najw)
        roznica = najw - najm
        if roznica == 0:
            wynik += 1
            break
        if liczba == roznica:
            break
        wynik += 1

    return wynik
            
        
print(liczby_czterocyfrowe())


##    while wynik < 1000 or roznica < 1000:
##        liczba = roznica
##        lista_najm = sorted(list(str(liczba)))
##        lista_najw = sorted(list(str(liczba)),reverse=True)
##        najw = ""
##        najm = ""
##        if len(lista_najw) < 4:
##            break
##        for i in range(4):
##            najw += lista_najw[i]
##            najm += lista_najm[i]
##        najm = int(najm)
##        najw = int(najw)
##        roznica = najw - najm
##        
##        if liczba == roznica or (roznica < 1000 and roznica != 0):
##            print(liczba,roznica)
##            break
##        wynik += 1

































