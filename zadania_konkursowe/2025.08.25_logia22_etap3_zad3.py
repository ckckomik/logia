
def wspinaczka():
    w,k = list(map(int,input().split()))
    lista = []
    skrajne = [False] * (w * k)
    sumy = [] 
    temp = []

    for i in range(w):
        wejscie = list(map(int,input().split()))
        if i == w - 1:
            sumy = wejscie
        temp.insert(0,wejscie)
    
    for i in range(w):
        for j in range(k):
            lista.append(temp[i][j])

    for i in range(w * k):
        if i % k == 0 or (i + 1) % k == 0:
            skrajne[i] = True

    for i in range(k, w * k):
        if skrajne[i]:
            if i % k == 0: # pocz skr
                poprz_skr_koncowy = sumy[- 1]
                wiersz_przed = sumy[i - k]
                wartosc = lista[i] + max(poprz_skr_koncowy,wiersz_przed,sumy[i - k + 1])
            else:
                wiersz_przed = sumy[i - k]
                wartosc = lista[i] + max(wiersz_przed,sumy[i - k - 1],sumy[i - k * 2 + 1])
        else:
            wiersz_przed = sumy[i - k]
            wiersz_przed_przed = sumy[i - k - 1]
            wiersz_przed_po = sumy[i - k + 1]
            wartosc = lista[i] + max(wiersz_przed,wiersz_przed_przed,wiersz_przed_po)

        sumy.append(wartosc)

    return max(sumy)


print(wspinaczka())




























