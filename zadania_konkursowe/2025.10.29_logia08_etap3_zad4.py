import copy

def ANAGRAMY(wyrazy):
    wynik = []
    temp = copy.copy(wyrazy)

    while len(wyrazy) > 0:
        wynik.append([wyrazy[0]])
        wyrazy.pop(0)
        idxy = []
        for wyraz in range(len(wyrazy)):
            if sorted(list(wyrazy[wyraz])) == sorted(list(wynik[-1][0])):
                wynik[-1].append(wyrazy[wyraz])
                idxy.append(wyraz)
        idxy = sorted(idxy)[::-1]
        for i in range(len(idxy)):
            wyrazy.pop(idxy[i])

    return wynik



print(ANAGRAMY(["kto","tyran","kra","kot","pies","tok","narty","rak"]))




































