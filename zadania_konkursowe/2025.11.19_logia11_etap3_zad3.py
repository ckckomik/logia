from math import *
import copy

def szerszy_zakr(w,m):#zakladajac ze tu klamstwo
    szerszy = []
    m.pop(m.index(min(m)))
    w.pop(w.index(max(w)))
    szerszy.append(max(w))
    szerszy.append(min(m))
    return szerszy

def wezszy_zakr(w,m): 
    wezszy = []
    szerszy = szerszy_zakr(w,m)
    if min(m) <= szerszy[0]:
        m.pop(m.index(min(m)))
        m.append(szerszy[1])
    if max(w) >= szerszy[1]:
        w.pop(w.index(max(w)))
        w.append(szerszy[0])
    wezszy.append(max(w))
    wezszy.append(min(m))
    return wezszy

def zliczanie(r):
    for i in r:
        if r.count(i) >= 2:
            return i
    return False

def JAKIE(maxi,pytania):
    wynik = []
    w = []
    m = []
    r = []     
    for p in pytania:
        if p[1] == "m":
            m.append(p[0])
        elif p[1] == "w":
            w.append(p[0])
        else:
            r.append(p[0])
    if len(m) < 2:
        m.append(maxi)
        if len(m) == 1:
            m.append(maxi)
    if len(w) < 2:
        w.append(0)
        if len(w) == 1:
            w.append(0)
            
    kopiam = copy.copy(m)
    kopiaw = copy.copy(w)
    szerszy = szerszy_zakr(w,m)
    m = kopiam
    w = kopiaw
    wezszy = wezszy_zakr(w,m)
    if len(r) >= 2:
        if len(r) > 2:
            if zliczanie(r) != False:
                return [[zliczanie(r),zliczanie(r)]]
            for i in range(len(r)):
                if r[i] > wezszy[0] and r[i] < wezszy[1]:
                    wynik.append([r[i],r[i]])
            
        for i in range(len(r)):
            #zakladajac ze to drugie = falszywe
            if r[i] > wezszy[0] and r[i] < wezszy[1]:
                wynik.append([r[i],r[i]])
    elif len(r) == 1:
        zgadza_sie = False
        if r[0] < szerszy[1] and r[0] > szerszy[0]:
            wynik.append([r[0],r[0]])
            zgadza_sie = True
        if zgadza_sie:
            wezszy[0] += 1
            wezszy[1] -= 1
            wynik.append(wezszy)
        else:
            szerszy[0] += 1
            szerszy[1] -= 1
            wynik.append(szerszy) 
    else:
        szerszy[0] += 1
        szerszy[1] -= 1
        wynik.append(szerszy)

    wynik = sorted(wynik)
    return wynik



print(JAKIE(10,[[5,"m"],[2,"w"],[4,"m"],[1,"w"]]))
print(JAKIE(10,[[5,"m"],[2,"w"],[1,"w"],[6,"r"]]))
print("własne:")
print(JAKIE(10,[[5,"r"],[6,"r"]]))
print(JAKIE(10,[[5,"r"],[6,"r"],[6,"r"]]))
print(JAKIE(10,[[5,"m"],[6,"r"]]))
print(JAKIE(10,[[5,"m"],[2,"w"],[4,"m"],[100,"w"]]))
print(JAKIE(10,[[5,"m"],[2,"r"],[4,"m"],[100,"w"]]))



