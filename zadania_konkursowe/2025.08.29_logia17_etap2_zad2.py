
def maksos(lista):
    wynik = 0
    dlugosc = 1
    n = len(lista)
    czy1 = True
    czy2 = True
    czy3 = True

    for i in range(n):
        if i == n - 1 and czy1 == False:
            print(":)")
            dlugosc += 1
            if czy2 == False:
                dlugosc += 1
                if czy3 == False:
                    dlugosc += 1
        if i == n - 1:
            dlugosc += 1
            wynik = max(wynik,dlugosc)
            print(lista[i],dlugosc,wynik,czy1,czy2,czy3)
            break

        if abs(lista[i] - lista[i + 1]) > 3:
            wynik = max(wynik,dlugosc)
            dlugosc = 0
            if i > 0 and lista[0] in [1,2,3]:
                czy1 = False
                if i > 1 and lista[1] in [1,2,3]:
                    czy2 = False
                    if n > 2 and i > 2 and lista[2] in [1,2,3]:
                        czy3 = False

        dlugosc += 1
        print(lista[i],dlugosc,wynik,czy1,czy2,czy3)

    return wynik


print(maksos([1,4,7,11,13,14,15,16,20]))
print(maksos([1,4,7,13,14,15,20]))

##print(maksos([1,2,3,4,5,8]))
##print(maksos([1,4,7,13,14,15,20]))
##print(maksos([1,4,7,13,14,15,20]))


    
##if i == n - 1 and dlugosc < n:
##            dlugosc += 1
##            if lista[0] in [1,2,3] and dlugosc < n:
##                dlugosc += 1
##                if lista[1] in [1,2,3] and dlugosc < n - 1:
##                    dlugosc += 1
##                    if lista[2] in [1,2,3] and dlugosc < n - 2:
##                        dlugosc += 1
##            wynik = max(wynik,dlugosc)
##            
##        if i == n - 1:
##            break
##
##        if i in [0,1,2] and lista[i] in [1,2,3]:
##            dlugosc += 1 #bo ta od konca ten element no
##
##        if abs(lista[i] - lista[i + 1]) > 3:
##            wynik = max(wynik,dlugosc)
##            dlugosc = 0
##        dlugosc += 1





