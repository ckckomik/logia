
def maxu(lista):
    wynik = 0
    najw = 0
    dl = len(lista)

    for i in range(dl):
        najw = max(najw,max(lista[i]))
    
    sekundy = [0 for i in range(najw + 5)]

    for i in range(dl):
        for j in range(lista[i][0],lista[i][-1] + 1):
            sekundy[j] += 1

    print(max(sekundy))



maxu([[1,2],[2,2]])
maxu([[1,10],[2,8],[3,6]])
maxu([[1,2],[2,3],[1,10],[2,2],[5,5]])
##print("koniec")


