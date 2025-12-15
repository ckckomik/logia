def piramida():
    zostalo = int(input())
    wynik = 0
    teraz = 1
    while zostalo > 0:
        wynik += 1
        nast = teraz + 1
        zostalo -= teraz
        if nast > zostalo:
            zostalo = 0
            break
        teraz = nast
    return wynik

print(piramida())
