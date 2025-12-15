def palindrom():
    napis = input()
    wynik = []
    liczba_wyst = [0] * 26
    czy_znaleziona = False

    for i in range(len(napis)):
        liczba_wyst[ord(napis[i])-97] += 1

    for i in range(26):
        if liczba_wyst[i] %2 == 1 and czy_znaleziona == False:
            czy_znaleziona = True
            liczba_wyst[i] -= 1
            wynik.append(chr(i + 97))
            
        elif liczba_wyst[i] %2 == 1:
            liczba_wyst[i] -= 1

    for i in range(25,-1,-1):
        for j in range(int(liczba_wyst[i]/2)):
            wynik.insert(0,chr(i + 97))
            wynik.append(chr(i + 97))

    return wynik
    

print(*palindrom(),sep='')






































