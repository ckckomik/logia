from math import *


def planeta(n,adresy):
    wynik = 0
    dl = len(adresy)
    osiedla = [[]for i in range(dl)]
    statusy = [[]for i in range(dl)] #nwm czy 1 nie trzeba bedzie potem dodac

    
    for i in range(dl):
        temp = 0
        for j in range(dl):
            opcja1_pierwsze_wspolrzedne = abs(adresy[i][0] - adresy[j][0])
            opcja1_drugie_wspolrzedne = abs(adresy[i][1] - adresy[j][1])
            opcja2_pierwsze_wspolrzedne = abs(n + adresy[i][0] - adresy[j][0])
            opcja2_drugie_wspolrzedne = abs(n + adresy[i][1] - adresy[j][1])
            
            min_odl = min(opcja1_pierwsze_wspolrzedne + opcja1_drugie_wspolrzedne,
                          opcja1_pierwsze_wspolrzedne + opcja2_drugie_wspolrzedne,
                          opcja2_pierwsze_wspolrzedne + opcja2_drugie_wspolrzedne)
            if min_odl <= 5 and i != j:
                statusy[i].append("tak") # czy moga byc razem w osiedlu
            else:
                statusy[i].append("nie_lub_to_ten_sam")
##    print(statusy)

    for i in range(dl):
        temp = 1
        osiedla[i].append(statusy[i])
        for j in range(dl):
            if i == j:
                continue
##            if "tak" in any(osiedla[i]):
##                osiedla[i].append(statusy[j])
            for k in range(len(osiedla[i])):
                if osiedla[i][k][j] == "tak":
                    osiedla[i].append(statusy[j])
                    break
##    print("M")
##    print(osiedla)
    najw = 1
    for i in range(dl):
        if len(osiedla[i]) > najw:
            najw = len(osiedla[i])
    print(najw)

    
                
##                temp += 1
##                print(min_odl)
##                print(i,j,temp)
##                print()
##                wynik = max(wynik,temp)
##    print(osiedla)





planeta(12,[[3,1],[1,1],[1,3],[2,12],[9,5],[8,6]])
planeta(100,[[6,6],[6,11],[11,6],[11,11],[80,80]])
print()
planeta(2,[[1,1],[2,1]]) #moje
planeta(3,[[1,2],[1,3],[3,3]])
planeta(100,[[1,5],[3,2],[80,90],[2,2]])



##            print(opcja1_pierwsze_wspolrzedne,opcja1_drugie_wspolrzedne)


##            wybor1 = opcja1_pierwsze_wspolrzedne + opcja1_drugie_wspolrzedne
##            wybor2 = opcja2_pierwsze_wspolrzedne + opcja2_drugie_wspolrzedne
##            min_odl = min(wybor1,wybor2)

##    for i in range(dl):
##        temp = 0
##        for j in range(dl):
##            opcja1_pierwsze_wspolrzedne = abs(adresy[i][0] - adresy[j][0])
##            opcja1_drugie_wspolrzedne = abs(adresy[i][1] - adresy[j][1])
####            print(opcja1_pierwsze_wspolrzedne,opcja1_drugie_wspolrzedne)
##            opcja2_pierwsze_wspolrzedne = abs(n + adresy[i][0] - adresy[j][0])
##            opcja2_drugie_wspolrzedne = abs(n + adresy[i][1] - adresy[j][1])
##            
##
##            min_odl = min(opcja1_pierwsze_wspolrzedne + opcja1_drugie_wspolrzedne,
##                          opcja1_pierwsze_wspolrzedne + opcja2_drugie_wspolrzedne,
##                          opcja2_pierwsze_wspolrzedne + opcja2_drugie_wspolrzedne)
##            if min_odl <= 5:
##                temp += 1
##                print(min_odl)
##                print(i,j,temp)
##                print()
##                wynik = max(wynik,temp)
##    print(wynik)













    
