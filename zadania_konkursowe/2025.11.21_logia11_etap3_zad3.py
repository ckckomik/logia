
def JAKIE(maxi,pytania):
    wynik = []
    poprawne = []
    for pomyslana in range(1,maxi):
        klamstwa = 0
        for wartosc,odp in pytania:
            if odp == "w" and pomyslana <= wartosc:
                klamstwa += 1
            elif odp == "m" and pomyslana >= wartosc:
                klamstwa += 1
            elif odp == "r" and pomyslana != wartosc:
                klamstwa += 1
        if klamstwa <= 1:
            poprawne.append(pomyslana)
    for i in range(len(poprawne)):
        liczba = poprawne[i]
        if i == 0 or (liczba - poprawne[i-1]) > 1:
            wynik.append([liczba,liczba])
        else:
            wynik[-1][1] += 1
    print(wynik)





JAKIE(10,[[5,"m"],[2,"w"],[4,"m"],[1,"w"]])
JAKIE(10,[[5,"m"],[2,"w"],[6,"r"],[1,"w"]])


























