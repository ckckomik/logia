from math import *
import copy

def roznicowanie(wczesniejszy,pozniejszy):
    r_minut = 0
    if len(str(wczesniejszy)) == 3:
        wcz_min = int(str(wczesniejszy)[1:3])
        wcz_godz = int(str(wczesniejszy)[0])
    else:
        wcz_min = int(str(wczesniejszy)[2:4])
        wcz_godz = int(str(wczesniejszy)[0:2])
    if len(str(pozniejszy)) == 3:
        poz_min = int(str(pozniejszy)[1:3])
        poz_godz = int(str(pozniejszy)[0])
    else:
        poz_min = int(str(pozniejszy)[2:4])
        poz_godz = int(str(pozniejszy)[0:2])
    r_minut += abs(wcz_godz - poz_godz) * 60
    r_minut += abs(poz_min - wcz_min)
    return r_minut

def tworzenie(wczesniejszy,ile,dod_czy_odj):
    if len(str(wczesniejszy)) == 3:
        godz = int(str(wczesniejszy)[0])
        minuty = int(str(wczesniejszy)[1:3])
    else:
        godz = int(str(wczesniejszy)[0:2])
        minuty = int(str(wczesniejszy)[2:4])
        
    if dod_czy_odj == "dod":
        minuty += ile
        godz += minuty // 60
        minuty = minuty % 60
    else:
        minuty -= ile
        while minuty < 0:
            godz -= 1
            minuty += 60
    minuty = int(minuty)
    godz = int(godz)
    if len(str(minuty)) == 1:
        minuty = "0" + str(minuty)
    return int(str(godz) + str(minuty))

def odjazd(wczesniejszy,ile,kopia):
    x = 1
    stworzony = tworzenie(wczesniejszy,ile,"dod")
    while True:
        if [1,stworzony] not in kopia and [2,stworzony] not in kopia:
            return stworzony
        if ([1, tworzenie(stworzony,x,"dod")] not in kopia) and ([2, tworzenie(stworzony,x,"dod")] not in kopia) and tworzenie(stworzony,x,"dod") <= 2300:
            return tworzenie(stworzony,x,"dod")
        
        if [1,tworzenie(stworzony,x,"odj")] not in kopia and [2,tworzenie(stworzony,x,"odj")] not in kopia and tworzenie(stworzony,x,"odj") >= 500:
            return tworzenie(stworzony,x,"odj")
        x += 1

def NRJ(rj):
    kopia = copy.copy(rj)
    dl = len(rj)

    for w in range(dl):
        rodzaj = rj[w][0]
        wczesniejszy = rj[w][1]
        for p in range(w + 1,dl):
            if rodzaj == rj[p][0]:
                pozniejszy = rj[p][1]
                roznica = roznicowanie(wczesniejszy,pozniejszy)
                nowa = odjazd(wczesniejszy,roznica / 2,kopia)
                kopia.append([rodzaj,nowa])

    kopia = sorted(kopia,key = lambda x: x[1])
    print(kopia)



NRJ([[1,700],[2,707],[1,720]])
NRJ([[1,701],[2,710],[1,715],[2,720]])
#wlasne:
NRJ([[1,700],[2,725],[1,1920]])
NRJ([[1,500],[1,2300]])











































