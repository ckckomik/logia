
def rekurencja(tabela,idx,poprz,napis):
    nie_skr_gora = idx > 9
    nie_skr_dol = idx < 90
    nie_skr_lewo = idx % 10 != 0
    nie_skr_prawo = idx not in [9,19,29,39,49,59,69,79,89,99]

    if poprz == None:
        if len(napis) == 1 and tabela[idx] == napis:
            return "znalazl"
        if poprz == None:
            if tabela[idx] == napis[0]:
                if nie_skr_gora and tabela[idx-10] == napis[1]:
                    if rekurencja(tabela,idx-10,idx,napis[1:len(napis)]):
                        return "znalazl"
                if nie_skr_dol and tabela[idx+10] == napis[1]:
                    if rekurencja(tabela,idx+10,idx,napis[1:len(napis)]):
                        return "znalazl"
                if nie_skr_lewo and tabela[idx-1] == napis[1]:
                    if rekurencja(tabela,idx-1,idx,napis[1:len(napis)]):
                        return "znalazl"
                if nie_skr_prawo and tabela[idx+1] == napis[1]:
                    if rekurencja(tabela,idx+1,idx,napis[1:len(napis)]):
                        return "znalazl"
    else:
        if len(napis) == 1 and tabela[idx] == napis[0]:
            return True
        if nie_skr_gora and tabela[idx-10] == napis[1]:
            if rekurencja(tabela,idx-10,idx,napis[1:len(napis)]):
                return True
        if nie_skr_dol and tabela[idx+10] == napis[1]:
            if rekurencja(tabela,idx+10,idx,napis[1:len(napis)]):
                return True
        if nie_skr_lewo and tabela[idx-1] == napis[1]:
            if rekurencja(tabela,idx-1,idx,napis[1:len(napis)]):
                return True
        if nie_skr_prawo and tabela[idx+1] == napis[1]:
            if rekurencja(tabela,idx+1,idx,napis[1:len(napis)]):
                return True

def ukryte_wyrazy():
    tabela = input()
    slowo = input()
    for i in range(100):
        if rekurencja(tabela,i,None,slowo) == "znalazl":
            return i + 1
    return -1


print(ukryte_wyrazy())



##    if idx == 100:
##        return -1
##    if idx == 53:
##        print("tutaj")
##    nie_skr_gora = idx > 9
##    nie_skr_dol = idx < 90
##    nie_skr_lewo = idx % 10 != 0
##    nie_skr_prawo = idx not in [9,19,29,39,49,59,69,79,89,99]
####    print(nie_skr_gora,nie_skr_dol,nie_skr_lewo,nie_skr_prawo)
##    
##    if poprz == None:
##        if tabela[idx] == napis[0]:
##            if len(napis) == 1:
##                return idx
##            if nie_skr_gora and tabela[idx-10] == napis[1]:
##                if rekurencja(tabela,idx-10,idx,napis[1:len(napis)]):
##                    return idx
##            if nie_skr_dol and tabela[idx+10] == napis[1]:
##                if rekurencja(tabela,idx+10,idx,napis[1:len(napis)]):
##                    return idx
##            if nie_skr_lewo and tabela[idx-1] == napis[1]:
##                if rekurencja(tabela,idx-1,idx,napis[1:len(napis)]):
##                    return idx
##            if nie_skr_prawo and tabela[idx+1] == napis[1]:
##                if rekurencja(tabela,idx+1,idx,napis[1:len(napis)]):
##                    return idx
##            return "nic"
##        else:
##            if rekurencja(tabela,idx+1,None,napis) == "nic":
##                return "nic"
##    else:
##        if tabela[idx] == napis[0]:
##            if len(napis) == 1:
##                return True
##            if nie_skr_gora and tabela[idx-10] == napis[1]:
##                if rekurencja(tabela,idx-10,idx,napis[1:len(napis)]):
##                    return True
##            if nie_skr_dol and tabela[idx+10] == napis[1]:
##                if rekurencja(tabela,idx+10,idx,napis[1:len(napis)]):
##                    return True
##            if nie_skr_lewo and tabela[idx-1] == napis[1]:
##                if rekurencja(tabela,idx-1,idx,napis[1:len(napis)]):
##                    return True
##            if nie_skr_prawo and tabela[idx+1] == napis[1]:
##                if rekurencja(tabela,idx+1,idx,napis[1:len(napis)]):
##                    return True
##        return -1




























