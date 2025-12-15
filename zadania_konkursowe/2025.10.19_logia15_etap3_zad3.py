
def abc(napis,kolejnosc,numer):
    numer -= 1 # bo idxy
    wyniki = []
    pocz = 0
    
    def rekurencja(napis,kolejnosc,ulozone = ""):
        if len(napis) == 0:
            if kolejnosc[0] in ulozone and kolejnosc[1] in ulozone and kolejnosc[2] in ulozone:
                wyniki.append(ulozone)
            return
        if napis[0] == kolejnosc[0]:
            rekurencja(napis[1:len(napis)],kolejnosc,ulozone + napis[0])
            rekurencja(napis[1:len(napis)],kolejnosc,ulozone)
        elif napis[0] == kolejnosc[1]:
            if kolejnosc[0] in ulozone:
                rekurencja(napis[1:len(napis)],kolejnosc,ulozone + napis[0])
            rekurencja(napis[1:len(napis)],kolejnosc,ulozone)
            
        elif napis[0] == kolejnosc[2]:
            if kolejnosc[0] in ulozone and kolejnosc[1] in ulozone:
                rekurencja(napis[1:len(napis)],kolejnosc,ulozone + napis[0])
            rekurencja(napis[1:len(napis)],kolejnosc,ulozone)
        else:
            rekurencja(napis[1:len(napis)],kolejnosc,ulozone + napis[0])
            rekurencja(napis[1:len(napis)],kolejnosc,ulozone)
            
        if len(napis) == 1:
            if kolejnosc[0] in ulozone and kolejnosc[1] in ulozone and kolejnosc[2] in ulozone:
                wyniki.append(ulozone)
            return

    while len(napis) - pocz - 1 >= 3:
        rekurencja(napis[pocz:len(napis)],kolejnosc)
        pocz += 1
    wyniki = sorted(set(wyniki))
    if len(wyniki) <= numer:
        return ""
    print(wyniki[numer])


abc("abebc","abc",5)
abc("xabacxy","abc",3) 	





































