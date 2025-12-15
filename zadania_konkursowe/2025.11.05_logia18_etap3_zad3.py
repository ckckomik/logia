
def zakres(kolejnosci,strona,n):
    od = 0
    do = n-1
    for i in range(len(kolejnosci)):
        if kolejnosci[i][0] == strona:
            do -= 1
        elif kolejnosci[i][1] == strona:
            od += 1
    return [od,do]

def strony(n,kolejnosci):
    ile = []
    stronki = []
    for i in range(len(kolejnosci)):
        if kolejnosci[i][0] not in stronki:
            stronki.append(kolejnosci[i][0])
        if kolejnosci[i][1] not in stronki:
            stronki.append(kolejnosci[i][1])

    def rekurencja(strona,ulozenie,ile_zost,idx):
        zakr = zakres(kolejnosci,strona,n)
        if idx >= zakr[0] and idx <= zakr[1]:
            ulozenie += strona
        else:
            return 
        if ile_zost == 0 or len(ulozenie) == n:
            ile.append(ulozenie)
        for s in stronki:
            if s == strona:
                continue
            zakresik = zakres(kolejnosci,s,n)
            if s not in ulozenie and idx + 1 >= zakresik[0] and idx + 1 <= zakresik[1]:
                rekurencja(s,ulozenie,ile_zost - 1,idx + 1)
        
    for lit in stronki:
        rekurencja(lit,"",n,0)

    print(len(ile))


strony(2,["ba"])
strony(4,["ab","ac","ad","db"])



























