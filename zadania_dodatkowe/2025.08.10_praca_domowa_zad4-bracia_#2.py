
def bracia():
    n = int(input())
    lista = list(map(int,input().split()))
    wynik = 1
    odcinki = [[-1,-1] for i in range(max(lista))] 
    
    for i in range(n):
        if odcinki[lista[i] - 1][0] == -1:
            odcinki[lista[i] - 1][0] = i
        elif odcinki[lista[i] - 1][0] > -1 and odcinki[lista[i] - 1][1] < i:
            odcinki[lista[i] - 1][1] = i

    while [-1,-1] in odcinki:
        odcinki.remove([-1,-1])

    for i in range(len(odcinki)):
        if odcinki[i][1] == -1:
            odcinki[i][1] = odcinki[i][0]
        
    odcinki = sorted(odcinki,key = lambda x: x[1])
    teraz = 0

    for i in range(1,len(odcinki)):
        if odcinki[teraz - 1][1] < odcinki[teraz][0]:
            wynik += 1
            teraz += 1
        else:
            teraz += 1

    print(wynik)


bracia()































