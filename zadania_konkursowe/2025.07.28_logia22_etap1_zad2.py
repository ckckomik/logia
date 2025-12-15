def nasluch():
    ciag1,ciag2 = input().split()
    dziesiatki = 0
    jednosci = 0
    statusy1 = [True] * len(ciag1)
    statusy2 = [True] * len(ciag2)
    
    for i in range(4):
        if ciag1[i] == ciag2[i]:
            dziesiatki += 1
            statusy1[i] = False
            statusy2[i] = False

    for i in range(4):
        for j in range(4):
            if ciag1[i] == ciag2[j] and statusy1[i] == True and statusy2[j] == True:
                jednosci += 1
                statusy1[i] = False
                statusy2[j] = False

    wynik = dziesiatki * 10 + jednosci
    return wynik
    
print(nasluch())




































