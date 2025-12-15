import copy

def polaczenia(teraz,przystanki):
    dostepne = []
    for p in przystanki:
        if p[0] == teraz:
            dostepne.append(p[1])
    for p in przystanki:
        if p[1] == teraz:
            dostepne.append(p[0])
    dostepne = sorted(set(dostepne))
    return dostepne

def droga(przystanki):
    wyniki = []
    def rekurencja(przystanki,odwiedzone,dl_trasy,teraz):
        if teraz == "Z":
            wyniki.append(dl_trasy)
            return
        dostepne = polaczenia(teraz,przystanki)
        for polaczenie in dostepne:
            if polaczenie not in odwiedzone:
                kopia = copy.copy(odwiedzone)
                kopia.append(polaczenie)
                rekurencja(przystanki,kopia,dl_trasy + 1,polaczenie)
                
    rekurencja(przystanki,["A"],0,"A")
    if wyniki == []:
        return -1
    return wyniki[0]


print(droga([["A","B"],["Z","D"]]))
print(droga([["A","B"],["G","H"],["B","C"],["Z","C"]]))
print(droga([["Z","D"],["A","B"],["F","B"],["B","C"],["C","D"],["D","F"]]))































