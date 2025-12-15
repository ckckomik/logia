
def deszyfr(szyfr):
    n = len(szyfr)
    wynik = [""] * n
    lista = [[0] for i in range(n)]
    pol_pierwsze = [i + 20 for i in range(1,14)]
    pol_drugie = [i + 40 for i in range(1,14)]
    alfabet = pol_pierwsze + pol_drugie
    
    for i in range(n):
        liczba = szyfr[i]
        for j in range(0,len(str(liczba)),2):
            lista[i].append(int(str(liczba)[j] + str(liczba)[j + 1]))
        lista[i].pop(0)
    
    for i in range(n):
        for j in lista[i]:
            idx = alfabet.index(j)
            wynik[i] += chr(97 + idx)

    print(wynik)


deszyfr([31452122])
deszyfr([232821473121, 22212252, 30212729])
deszyfr([332131425021, 4321412925413121])































