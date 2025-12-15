

def GRA(kość,moneta,limit):
    kosc = kość
    strona1 = kosc
    strona2 = 7 - kosc
    liczba_graczy = len(moneta[0])
    liczba_tur = len(moneta)
    wynik = [0 for i in range(liczba_graczy)]
    boczne_sciany = []
    for i in range(1,7):
        if i not in [strona1,strona2]:
            boczne_sciany.append(i)

    for gracz in range(liczba_graczy):
        punkty = 0
        numer = 1
        udalo_sie = False
        for tura in range(liczba_tur):
            if moneta[tura][gracz] == "o":
                punkty += max(boczne_sciany)
            else:
                punkty += min(boczne_sciany)
            if punkty >= limit:
                udalo_sie = True
                break
            numer += 1
        if udalo_sie:
            wynik[gracz] = numer
            
    return wynik


print(GRA(3,[["o","r"],["r","r"],["r","o"]],7))
print(GRA(4,[["o"],["r"],["r"]],7))
print(GRA(4,[["o","r","r"],["r","o","r"]],5))
























