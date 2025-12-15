from math import *
import copy

def pole(n,ruchy):
    teraz_k = ruchy[0][0]
    teraz_w = ruchy[0][1]
    ruch = 1
    wiersz = [0 for i in range(n*2-1)]
    wiersze = [copy.copy(wiersz) for i in range((n*2)-1)]
    wiersze[teraz_w-1][teraz_k-1] += 1
    
    while ruch < len(ruchy):
        jestesmy_na_celu = False
        doc_k = ruchy[ruch][0]
        doc_w = ruchy[ruch][1]
        if teraz_k < doc_k and teraz_w < doc_w:
            #skos gora prawo
            teraz_k += 1
            teraz_w += 1
        elif teraz_k > doc_k and teraz_w > doc_w:
            #skos dol lewo
            teraz_k -= 1
            teraz_w -= 1
        elif teraz_w > doc_w:
            #dol
            teraz_w -= 1
        elif teraz_w < doc_w:
            #gora
            teraz_w += 1
        elif teraz_k > doc_k:
            #skos gora lewo
            teraz_k -= 1
        elif teraz_k < doc_k:
            #skos dol prawo
            teraz_k += 1
        else:
            #stoimy na celu
            ruch += 1
            jestesmy_na_celu = True
        if jestesmy_na_celu == False:
            wiersze[teraz_w-1][teraz_k-1] += 1
        if wiersze[teraz_w-1][teraz_k-1] == 2:
            return [teraz_k,teraz_w]
        
    return 0


print(pole(4,[[4,7],[5,6],[5,4],[7,2]]))
print(pole(6,[[2,3],[5,6],[5,4],[1,4]]))
#wlasne:
print(pole(4,[[4,7],[5,6],[5,4],[7,2],[3,1],[1,1],[7,4]]))






































