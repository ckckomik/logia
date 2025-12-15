    
def JAKIE(maxi,pytania):
    zakresy = []
    dl = len(pytania)
    zakres = [1,maxi - 1]
    mozliwy = True
    poprzm = maxi - 1
    poprzw = 1

    for i in range(dl):
        odp = pytania[i]
        mniejsza = odp[1] == "m"
        wieksza = odp[1] == "w"
        rowna = odp[1] == "r"
        wartosc = odp[0]
        if mniejsza and wartosc < zakres[0]:
            mozliwy = False
            break
        if mniejsza:
            if zakres[1] > wartosc - 1:
                zakres[1] = poprzm
                poprzm = wartosc - 1
        if wieksza and wartosc > zakres[1]:
            mozliwy = False
            break
        if wieksza:
            if wartosc + 1 > zakres[0]:
                zakres[0] = poprzw
                poprzw = wartosc + 1
##            zakres[0] = max(zakres[0],wartosc + 1)
        if rowna:
            if wartosc >= zakres[0] and wartosc <= zakres[1]:
                zakres[0] = wartosc
                zakres[1] = wartosc
            else:
                mozliwy = False
                break
    if mozliwy:
        return zakres

    for pomin in range(dl):
        zakres = [1,maxi]
        mozliwy = True
        for i in range(dl):
            if i == pomin:
                continue
            odp = pytania[i]
            mniejsza = odp[1] == "m"
            wieksza = odp[1] == "w"
            rowna = odp[1] == "r"
            wartosc = odp[0]
            if mniejsza and wartosc < zakres[0]:
                mozliwy = False
                break
            if mniejsza:
                zakres[1] = min(zakres[1],wartosc - 1)
            if wieksza and wartosc > zakres[1]:
                mozliwy = False
                break
            if wieksza:
                zakres[0] = max(zakres[0],wartosc + 1)
            if rowna:
                if wartosc >= zakres[0] and wartosc <= zakres[1]:
                    zakres[0] = wartosc
                    zakres[1] = wartosc
                else:
                    mozliwy = False
                    break
        if mozliwy:
            zakresy.append(zakres)

    return sorted(zakresy)




print(JAKIE(10,[[5,"m"],[2,"w"],[4,"m"],[1,"w"]]))
print(JAKIE(10,[[5,"m"],[2,"w"],[1,"w"],[6,"r"]]))

































