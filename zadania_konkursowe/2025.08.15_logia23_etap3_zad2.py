
def dywan():
##    szer = 10
##    napis = "ZZZZPPPZZZZZZPPPPPZZZZPPPPPPPZZZZPPPPPZZZZZZPPPZZZ"
    szer = 10
    napis = "ZZZPZPPZPZPPPZPPPPPPZPPZPPPPPZ"
    szer = 5
    napis = "ZPZPZPZPZPZPPPZPZPZPZPZPZ"
    
    n = len(napis)
    wynik = 0
    Monia = []

    for m in range(0,len(napis)-szer+1,szer):
        Monia.append(napis[m:szer+m])
        
    for y in range(1,len(Monia) - 1):
        for x in range(1,szer - 1):
            if Monia[y][x] == "P" and Monia[y - 1][x] == "P" and Monia[y + 1][x] == "P" and Monia[y][x + 1] == "P" and Monia[y][x - 1] == "P":
                wynik += 1
                
    print(wynik)


dywan()





































