
def wiadomosc():
    szyfr = input().split()
    wynik = ""
    klawisze = [["0","+"],["1"," "],["2","a","b","c"],["3","d","e","f"],["4","g","h","i"],["5","j","k","l"],["6","m","n","o"],["7","p","q","r","s"],["8","t","u","v"],["9","w","x","y","z"]]

    for i in range(len(szyfr)):
        if szyfr[i] == "*" or szyfr[i] == "#":
            wynik += szyfr[i]
            continue

        wynik += klawisze[ int(szyfr[i][0]) ][ int(szyfr[i][1]) - 1 ]
        
    return wynik


print(wiadomosc())






























