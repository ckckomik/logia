
def SZYFR(klucz,listt):
    alfabet = klucz + "abcdefghijklmnopqrstuvwxyz"
    idx = 0
    szyfr = ""

    while len(alfabet) > 26:
        litera = alfabet[idx]
        idxy = []
        for i in range(idx+1,len(alfabet)):
            if alfabet[i] == litera:
                idxy.append(i)
        idxy = sorted(idxy)[::-1]
        for i in idxy:
            alfabet = alfabet[0:i] + alfabet[i+1:len(alfabet)]
        idx += 1

    for wyraz in range(len(listt)):
        for literka in listt[wyraz]:
            szyfr += alfabet[ord(literka) - 97]

    return szyfr


print(SZYFR("choinka",["ala","ma","kotka","i","lwa"]))
print(SZYFR("abrakadabrahokuspokus",["dookola","wojtek","biega","wolno"]))



































