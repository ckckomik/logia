from math import *

def od_najm(n):
    #Tu przerabiamy by byly cyfry od najm do najw
    posortowana=sorted(list(str(n)))
    druga=''
    for i in posortowana:
        druga+=str(i)
    zwracamy=int(druga)
    return(zwracamy)

def od_najw(n):
    #Tu przerabiamy aby cyfry byly od najw do najm
    lista=list(str(n))
    napis=''
    lista.sort(reverse=True)
    for i in lista:
        napis+=i
    napis=int(napis)
    return(napis)

def liczby_czterocyfrowe(liczba):
    licznik=-1
    teraz=liczba
    poprz=-1
    while poprz!=teraz:
        licznik+=1
        sort_najw = od_najw(teraz) 
        sort_najm = od_najm(teraz)
        roznica = sort_najw-sort_najm
        teraz = od_najw(roznica)
        poprz = sort_najw
    print(licznik)


liczby_czterocyfrowe(1234)
liczby_czterocyfrowe(2222)
liczby_czterocyfrowe(1224)


































