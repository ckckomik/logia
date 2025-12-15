
def anagramy():
    wyraz1 = "krab"
    wyraz2 = "barka"
    dl1 = len(wyraz1)
    dl2 = len(wyraz2)
    zlicz1 = [0] * 26
    zlicz2 = [0] * 26

    if abs(dl1 - dl2) > 1:
        return "nie"

    for i in range(dl1):
        zlicz1[ord(wyraz1[i]) - 97] += 1
        
    for i in range(dl2):
        zlicz2[ord(wyraz2[i]) - 97] += 1

    licznik = 0
    idx = -1
    idx2 = -1
    for i in range(26):
        roznica = abs(zlicz1[i] - zlicz2[i])
        if roznica > 1 or roznica == 1 and licznik >= 2:
            return "nie"
        if roznica == 1:
            if idx == -1:
                idx = i
            else:
                idx2 = i # to oznacza ze dwie lit sie roznia (w1,w2)
            licznik += 1

    






print(anagramy())






































