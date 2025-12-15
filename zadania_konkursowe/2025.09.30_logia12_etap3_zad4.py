from math import *

def zlicz(czasy,zakwaterowanie,msc_meczu):
    wyn = 0
    if zakwaterowanie == msc_meczu:
        return 0
    for czas in czasy:
        if zakwaterowanie in czas and msc_meczu in czas:
            wyn = int(czas[-1])
            break
        
    return wyn


def EURO(bazy,mecze,czasy):
    sumy_czasow = []
    n = len(bazy)
    liczba_m = len(mecze)

    for i in range(n):
        sumy_czasow.append([bazy[i][0]])
        sumy_czasow[i].append(0)
        akt_d = bazy[i][0]
        zakw = bazy[i][1]
        for j in range(liczba_m):
            if akt_d in mecze[j]:
                sumy_czasow[i][1] += zlicz(czasy,zakw,mecze[j][-1])

    najm = 10**67
    for i in sumy_czasow:
        if int(i[-1]) < najm:
            wynik = i[0]
            najm = int(i[-1])

    print(wynik)




EURO([["A","M1"],["B","M2"],["C","M1"],["D","M3"]],[["A","B","M1"],
      ["A","C","M1"],["A","D","M3"],["B","C","M1"],["B","D","M3"],
      ["C","D","M3"]],[["M1","M2","1"],["M1","M3","5"],["M2","M3","6"]])

EURO(
    [["D1", "M1"], ["D2", "M2"], ["D3", "M3"], ["D4", "M4"]],
    [
        ["D1", "D3", "M5"], ["D2", "D4", "M6"],
        ["D1", "D2", "M5"], ["D3", "D4", "M6"],
        ["D1", "D4", "M5"], ["D2", "D3", "M6"]
    ],
    [
        ["M1", "M5", "20"], ["M1", "M6", "5"],
        ["M2", "M5", "15"], ["M2", "M6", "10"],
        ["M3", "M5", "25"], ["M3", "M6", "20"],
        ["M4", "M5", "20"], ["M4", "M6", "20"]
    ]
)












    
